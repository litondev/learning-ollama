import requests

def ollama_api(prompt: str):
    url = "http://localhost:11434/api/generate"
    payload = {"model": "gemma3:1b", "prompt": prompt}
    response = requests.post(url, json=payload, stream=True)

    result = ""
    for line in response.iter_lines():
        if line:
            data = line.decode('utf-8')
            try:
                json_data = json.loads(data)
                if 'response' in json_data:
                    result += json_data['response']
            except json.JSONDecodeError:
                pass
    return result

if __name__ == "__main__":
    output = ollama_api("Buat puisi tentang AI dan manusia.")
    print(output)
