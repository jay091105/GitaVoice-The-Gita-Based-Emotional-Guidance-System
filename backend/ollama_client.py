import requests

OLLAMA_API_URL = "http://localhost:8000/generate"

def send_to_ollama(prompt):
    """
    Sends the structured prompt to the locally deployed Ollama LLM and retrieves the response.

    Args:
        prompt (str): The structured prompt to send.

    Returns:
        str: The response from the LLM.
    """
    response = requests.post(OLLAMA_API_URL, json={"prompt": prompt})
    if response.status_code == 200:
        return response.json().get("response", "")
    else:
        raise Exception(f"Failed to get response from Ollama: {response.status_code}")