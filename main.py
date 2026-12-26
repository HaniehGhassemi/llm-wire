import httpx

OLLAMA_REQUEST_URL = "http://localhost:11434/api/generate"
prompt = "Describe a cat in one sentence."

response = httpx.post(OLLAMA_REQUEST_URL, json={"prompt": prompt, "model": "llama3.2:1b","stream": False}, timeout=60)

data = response.json()
print(data["response"])