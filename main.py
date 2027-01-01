import httpx
import sys

OLLAMA_REQUEST_URL = "http://localhost:11434/api/generate"

try:
    prompt = sys.argv[1]

    if prompt:
        response = httpx.post(OLLAMA_REQUEST_URL, json={"prompt": prompt, "model": "llama3.2:1b","stream": False}, timeout=60)
        if response.status_code == 200:
            data = response.json()
            print(f"text: {data['response']}\n stop reason: {data['done_reason']}\n the number of prompt tokens: {data['prompt_eval_count']}\n the number of response tokens: {data['eval_count']}")
        elif response.status_code == 404:
            print("model not found. Please ensure that the model name is correct and that the model is available on the server.")
        else:
            print(f"Request failed with status code: {response.status_code}")
    else:
        print("Please provide a prompt as a command line argument.")
except httpx.TimeoutException as error:
    print("Request timed out. Please try again with a shorter prompt.")
except httpx.ConnectError as error:
    print("Failed to connect to the server. Please ensure that the server is running and accessible.")
except IndexError as error:
    print("Please provide a prompt as a command line argument.") 
except Exception as error:
    print(repr(error))

