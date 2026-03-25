from groq import Groq
from my_utils import get_env

def main():
    client = Groq(api_key=get_env("GROQ_API_KEY"))
    prompt = input("Enter prompt: ")

    try:
        response = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[{"role": "user", "content": prompt}]
        )
        print(response.choices[0].message.content)

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()