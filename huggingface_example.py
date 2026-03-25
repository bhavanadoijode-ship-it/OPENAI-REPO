import requests
from my_utils import get_env

def main():
    API_URL = "https://api-inference.huggingface.co/models/gpt2"
    headers = {"Authorization": f"Bearer {get_env('HUGGINGFACE_API_KEY')}"}

    prompt = input("Enter prompt: ")

    try:
        response = requests.post(API_URL, headers=headers, json={"inputs": prompt})
        print(response.json()[0]["generated_text"])

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()