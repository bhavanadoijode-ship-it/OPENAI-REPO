import requests
from my_utils import get_env

def main():
    url = f"{get_env('OLLAMA_BASE_URL')}/api/generate"
    prompt = input("Enter prompt: ")

    try:
        response = requests.post(url, json={
            "model": "llama3",
            "prompt": prompt
        })

        print(response.json()["response"])

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()