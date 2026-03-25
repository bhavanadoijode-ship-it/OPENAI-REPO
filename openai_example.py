from openai import OpenAI
from my_utils import get_env

def main():
    client = OpenAI(api_key=get_env("OPENAI_API_KEY"))

    prompt = input("Enter prompt: ")

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        print(response.choices[0].message.content)

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()