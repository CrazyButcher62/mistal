import os

from mistralai.client import Mistral


def main() -> None:
    api_key = os.environ.get("MISTRAL_API_KEY")
    if not api_key:
        raise EnvironmentError("MISTRAL_API_KEY is not set")

    client = Mistral(api_key=api_key)

    chat_response = client.chat.complete(
        model="mistral-5-0-flash",
        messages=[
            {
                "role": "user",
                "content": "Explain what a sandbox is in one sentence.",
            }
        ],
    )

    print(chat_response.choices[0].message.content)


if __name__ == "__main__":
    main()
