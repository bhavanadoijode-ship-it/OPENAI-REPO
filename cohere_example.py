print("Running...")

import cohere
from my_utils import get_env

def main():
    co = cohere.Client(get_env("COHERE_API_KEY"))

    prompt = input("Enter prompt: ")

    try:
        response = co.generate(
            model="command",
            prompt=prompt,
            max_tokens=100
        )
        print(response.generations[0].text)

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
   