import requests

class MessageApiClient:
    """
    A client to publish and update messages to a local API.
    """

    def __init__(self, host="localhost", port=5000, protocol="http"):
        """
        Initializes the API client with the server details.

        Args:
            host (str): The hostname or IP address of the server.
            port (int): The port the server is running on.
            protocol (str): The protocol to use (http or https).
        """
        self.base_url = f"{protocol}://{host}:{port}"
        self.headers = {'Content-Type': 'application/json'}
        print(f"ApiClient configured for server at: {self.base_url}")

    def _send_post_request(self, endpoint, payload_data):
        """
        A private helper method to send POST requests and handle responses.
        """
        url = f"{self.base_url}{endpoint}"
        try:
            # The 'requests' library simplifies this greatly.
            # Using the `json` parameter automatically converts the dictionary
            # to a JSON string and sets the 'Content-Type' header correctly.
            response = requests.post(url, json=payload_data, headers=self.headers, timeout=10)

            # This will raise an HTTPError if the HTTP request returned an unsuccessful status code (like 404 or 500).
            response.raise_for_status()

            # If the request was successful, return the JSON response from the server.
            return response.json()

        except requests.exceptions.RequestException as e:
            # This catches connection errors, timeouts, invalid URLs, etc.
            print(f"An error occurred while sending request to {url}: {e}")
            return None

    def publish_message(self, job_id, step_name, step_status):
        """
        Publishes a new message to the /messages endpoint.

        Args:
            job_id (str): The ID of the job.
            step_name (str): The name of the step.
            step_status (str): The status of the step (e.g., "Pending").

        Returns:
            dict: The JSON response from the server, or None if an error occurred.
        """
        print(f"Publishing message for job '{job_id}'...")
        payload = {
            "job_id": str(job_id),
            "step_name": step_name,
            "step_status": step_status
        }
        return self._send_post_request("/messages", payload)

    def update_message(self, job_id, step_name, global_percentage, step_percentage):
        """
        Updates an existing message using the /update endpoint.

        Args:
            job_id (str): The ID of the job.
            step_name (str): The name of the step.
            step_status (str): The new status of the step (e.g., "Completed").

        Returns:
            dict: The JSON response from the server, or None if an error occurred.
        """
        print(f"Updating message for job '{job_id}'...")
        payload = {
            "job_id": job_id,
            "module_name": "Analyzer",
            "percentage_global": global_percentage,
            "percentage_module": step_percentage,
            "step_name": step_name
        }
        return self._send_post_request("/update", payload)