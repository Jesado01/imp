# Directory Content: redis-basic

Generated on: 2025-09-18 16:41:54

## 📊 Metadata

- **Total Documents**: 10
- **Processed Text Files**: 10
- **Skipped Files**: 0
- **Error Files**: 0
- **Total Characters**: 14,886
- **Encoding Used**: utf-8

### File Types Breakdown

- **.py**: 2 files
- **.yml**: 2 files
- **.md**: 2 files
- **.json**: 2 files
- **.txt**: 2 files

### 🤖 LLM Text Detection Results

File extensions analyzed by LLM for text readability:

**Text-readable extensions found:**
- .json
- .md
- .py
- .txt
- .yml

## 📁 Directory Structure

```
redis-basic/
├── app.py (5.4KB)
├── docker-compose.yml (251.0B)
├── README.md (13.0B)
├── Redis-Basic.postman_collection.json (1.6KB)
└── requirements.txt (11.0B)
```

## 📄 File Contents

File starts here
### 📝 `README.md`

**Size**: 13 characters

```markdown
# redis-basic
```

---

File ends here
File starts here
### 📝 `Redis-Basic.postman_collection.json`

**Size**: 1,677 characters

```json
{
	"info": {
		"_postman_id": "d311481d-b6b5-4b82-9b3a-94b09a71d45a",
		"name": "Redis-Basic",
		"schema": "https://schema.getpostman.com/json/collection/v2.0.0/collection.json",
		"_exporter_id": "38181956"
	},
	"item": [
		{
			"name": "Send Message",
			"request": {
				"method": "POST",
				"header": [],
				"body": {
					"mode": "raw",
					"raw": "{\"job_id\": \"task-123\", \"status\": \"pending\"}",
					"options": {
						"raw": {
							"language": "json"
						}
					}
				},
				"url": "http://localhost:5000/messages"
			},
			"response": []
		},
		{
			"name": "Get Message",
			"request": {
				"method": "GET",
				"header": [],
				"url": "http://localhost:5000/messages/b5bfe820-aef0-4d2e-b2ea-1bea9b2386e2"
			},
			"response": []
		},
		{
			"name": "New Request",
			"request": {
				"method": "PUT",
				"header": [],
				"body": {
					"mode": "raw",
					"raw": "{\"result\": {\"output\": \"success\", \"data\": [1,2,3]}}",
					"options": {
						"raw": {
							"language": "json"
						}
					}
				},
				"url": "{\"result\": {\"output\": \"success\", \"data\": [1,2,3]}}"
			},
			"response": []
		},
		{
			"name": "Delete Message",
			"request": {
				"method": "DELETE",
				"header": [],
				"url": "http://localhost:5000/messages/b5bfe820-aef0-4d2e-b2ea-1bea9b2386e2"
			},
			"response": []
		},
		{
			"name": "Update Status Only",
			"request": {
				"method": "PUT",
				"header": [],
				"body": {
					"mode": "raw",
					"raw": "{\"status\": \"processing\"}",
					"options": {
						"raw": {
							"language": "json"
						}
					}
				},
				"url": "http://localhost:5000/messages/{uuid}/status"
			},
			"response": []
		}
	]
}
```

---

File ends here
File starts here
### 📝 `app.py`

**Size**: 5,491 characters

```python
from flask import Flask, request, jsonify
import redis
import json
import uuid
from typing import Optional, Dict, Any
from datetime import datetime

app = Flask(__name__)


class RedisMessageHandler:
    def __init__(self):
        # Initialize Redis connection
        self.redis_client = redis.Redis(
            host='localhost',
            port=6379,
            db=0,
            decode_responses=True
        )
        self.ttl_seconds = 600

    def test_connection(self):
        """Test if Redis connection is working"""
        try:
            self.redis_client.ping()
            return True
        except redis.ConnectionError:
            return False

    def create_message(self, job_id: str) -> str:
        """
        Create a new message with UUID key
        Returns the UUID of the created message
        """
        message_uuid = job_id

        # Create message hash with initial values
        message_data = {
            'job_id': job_id,
            'file_classification': 'Pending',
            'service_contract': 'Pending',
            'contract_extraction': 'Pending',
            'creation_plan': 'Pending',
            'execution_plan': 'Pending',
            'created_at': datetime.now().isoformat()
        }

        try:
            # Store as Redis hash
            self.redis_client.hset(message_uuid, mapping=message_data)

            # Set TTL (10 minutes)
            self.redis_client.expire(message_uuid, self.ttl_seconds)

            return message_uuid
        except Exception as e:
            print(f"Error creating message: {str(e)}")
            return None

    def get_message(self, message_uuid: str) -> Optional[Dict[str, Any]]:
        """Get message by UUID"""
        try:
            # Get all fields from the hash
            message_data = self.redis_client.hgetall(message_uuid)

            if not message_data:
                return None

            return message_data
        except Exception as e:
            print(f"Error getting message: {str(e)}")
            return None

    def delete_message(self, message_uuid: str) -> bool:
        """Delete message by UUID"""
        try:
            deleted_count = self.redis_client.delete(message_uuid)
            return deleted_count > 0
        except Exception as e:
            print(f"Error deleting message: {str(e)}")
            return False

    def update_status(self, message_uuid: str, status: Dict) -> bool:
        """Update only the status of a message"""
        try:
            print(message_uuid)
            if not self.redis_client.exists(message_uuid):
                return False

            for step_name, status in status.items():
                self.redis_client.hset(message_uuid, step_name, status)

            # Refresh TTL
            self.redis_client.expire(message_uuid, self.ttl_seconds)

            return True
        except Exception as e:
            print(f"Error updating status: {str(e)}")
            return False


# Create global Redis handler instance
redis_handler = RedisMessageHandler()


@app.route('/health', methods=['GET'])
def health_check():
    """Check if Redis connection is working"""
    if redis_handler.test_connection():
        return jsonify({'status': 'healthy', 'redis': 'connected'}), 200
    else:
        return jsonify({'status': 'unhealthy', 'redis': 'disconnected'}), 503


@app.route('/messages', methods=['POST'])
def create_message():
    """Create a new message"""
    data = request.get_json()

    if not data or 'job_id' not in data:
        return jsonify({'error': 'job_id is required'}), 400

    job_id = data['job_id']

    message_uuid = redis_handler.create_message(job_id)

    if message_uuid:
        return jsonify({
            'uuid': message_uuid,
            'status': 'Message created successfully',
            'ttl_seconds': redis_handler.ttl_seconds
        }), 201
    else:
        return jsonify({'error': 'Failed to create message'}), 500


@app.route('/messages/<message_uuid>', methods=['GET'])
def get_message(message_uuid: str):
    """Get message by UUID"""
    message = redis_handler.get_message(message_uuid)

    if message:
        return jsonify(message), 200
    else:
        return jsonify({'error': 'Message not found or expired'}), 404


@app.route('/update', methods=['POST'])
def update_status():
    """Update only the status of a message"""
    data = request.get_json()

    if not data or 'step_name' not in data:
        return jsonify({'error': 'step_name is required'}), 400

    job_id = data['job_id']
    step_name = data.get('step_name', 'initial')
    step_status = data.get('step_status', 'Pending')

    success = redis_handler.update_status(job_id, {step_name: step_status})

    if success:
        return jsonify({'status': 'Status updated successfully'}), 200
    else:
        return jsonify({'error': 'Message not found or failed to update'}), 404

@app.route('/messages/<message_uuid>', methods=['DELETE'])
def delete_message(message_uuid: str):
    """Delete message by UUID"""
    success = redis_handler.delete_message(message_uuid)

    if success:
        return jsonify({'status': 'Message deleted successfully'}), 200
    else:
        return jsonify({'error': 'Message not found'}), 404


if __name__ == '__main__':
    # Test Redis connection on startup
    if not redis_handler.test_connection():
        print("Warning: Could not connect to Redis. Make sure Redis server is running.")

    app.run(debug=True)
```

---

File ends here
File starts here
### 📝 `docker-compose.yml`

**Size**: 251 characters

```yaml
version: '3'
services:
  redis:
    image: redis:alpine
    container_name: redis-alpine
    ports:
      - "6379:6379"
    networks:
      - redis_net
    environment:
      - REDIS_REPLICATION_MODE=master

networks:
  redis_net:
    driver: bridge


```

---

File ends here
File starts here
### 📝 `requirements.txt`

**Size**: 11 characters

```text
Flask
redis
```

---

File ends here