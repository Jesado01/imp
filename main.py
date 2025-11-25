import pika
import json
import time
import threading
import os

from dotenv import load_dotenv
load_dotenv(override=True)

from agents.analyzer_core import CoreAnalyzerState
from agents.agent_setup import setup_agent_framework
from internal.markdown_definition import define_project_markdown


# --- Connection Details ---
RABBIT_HOST = 'localhost'
RABBIT_USER = 'guest'
RABBIT_PASS = 'guest'
CREDENTIALS = pika.PlainCredentials(RABBIT_USER, RABBIT_PASS)

# --- Queue Names ---
INPUT_QUEUE_NAME = 'analyzer_queue'
OUTPUT_QUEUE_NAME = 'refiner_queue'


def do_work(channel, delivery_tag, body):
    """
    This function runs in a separate thread and performs the slow task.
    """

    # 1. Parse message
    message = json.loads(json.loads(body.decode())['message'])
    message['input'] = message['input'].strip()
    message['output'] = message['output'].strip()
    message['name'] = message['name'].strip()
    print(message)


    print(f"    [Thread] Starting long-running task for message: {message}")

    # 2. Define document markdown
    markdown_config = dict(
        include_metadata=True,
        include_tree=True,
        include_file_contents=True,
        max_file_size_chars=300000
    )

    define_project_markdown(
        project_path=message['input'],
        output_path=message['output'],
        output_name=message['name'],
        config=markdown_config
    )
    # 3. Create initial state
    initial_state = CoreAnalyzerState(
        document_location=f"{message['output']}/{message['name']}.md",
        project_name=message['name'],
        module_results={},
        errors=[],
        current_module="",
        analysis_complete=False,
        id=None,
        document_chunks=[],
        partial_analyses=[],
        final_document="",
        message = message
    )

    # 2. Setup framework and get clients
    framework = setup_agent_framework(initial_state, api_key=os.getenv('ANTHROPIC_API_KEY'), send_message=True)
    # 4. Run the migration graph
    final_state = framework.start_analysis(initial_state)

    # 5. Check results
    if not os.path.exists(message['output']+'/output'):
        os.makedirs(message['output']+'/output')

    if final_state.get("final_document"):
        with open(f"{message['output']}/output/{message['name']}_analyzer.md", "w", encoding="utf-8") as f:
            f.write(final_state.get("final_document", "No final document was generated."))
    else:
        print("    [Thread] No final document was generated.")
        raise Exception("No final document was generated.")

    # This is the thread-safe way to publish a message from a background thread
    def publish_result():
        channel.basic_publish(
            exchange='',
            routing_key=OUTPUT_QUEUE_NAME,
            body=json.dumps(message)
        )
        print(f"[*] Sent result message to queue '{OUTPUT_QUEUE_NAME}'.\n")
        # Acknowledge the message only after the work is done and published
        channel.basic_ack(delivery_tag=delivery_tag)

    # Ask the main I/O loop to run the publish_result function
    channel.connection.add_callback_threadsafe(publish_result)


def process_message(channel, method, properties, body):
    """
    This callback is now very fast. It just starts a new thread.
    """
    print(f"[*] Received message. Offloading to a worker thread.")

    # Create and start a new thread to do the actual work
    worker_thread = threading.Thread(
        target=do_work,
        args=(channel, method.delivery_tag, body)
    )
    worker_thread.start()


def main():
    """Main function to set up the connection and start consuming."""
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host=RABBIT_HOST,
            credentials=CREDENTIALS
        )
    )
    channel = connection.channel()

    channel.queue_declare(queue=INPUT_QUEUE_NAME, durable=True)
    channel.queue_declare(queue=OUTPUT_QUEUE_NAME, durable=True)

    # Prevents the consumer from grabbing all messages at once if they are busy
    channel.basic_qos(prefetch_count=1)

    channel.basic_consume(
        queue=INPUT_QUEUE_NAME,
        on_message_callback=process_message
    )

    print(f"[*] Waiting for messages on queue '{INPUT_QUEUE_NAME}'. To exit press CTRL+C")
    try:
        channel.start_consuming()
    except KeyboardInterrupt:
        print("[-] Stopping consumer.")
        connection.close()


if __name__ == '__main__':
    main()