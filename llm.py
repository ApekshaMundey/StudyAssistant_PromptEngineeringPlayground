import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_response(prompt):

    response = requests.post(
    OLLAMA_URL,
    json={
        "model":"gemma3:4b",
        "prompt":prompt,
        "stream":True
    },
    stream=True
    )
    
    return response.json()["response"]