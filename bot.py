import os
from typing import Optional

from dotenv import load_dotenv
from openai import OpenAI


def build_client() -> OpenAI:
    """
    Create an OpenAI-compatible client pointed at OpenRouter.
    """
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENROUTER_API_KEY is missing. Add it to your environment or .env file."
        )

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )


def generate_ai_response(client: OpenAI, user_input: str, model: str) -> str:
    """
    Ask the model for a helpful response to user input.
    """
    completion = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful, friendly assistant for students.",
            },
            {"role": "user", "content": user_input},
        ],
        temperature=0.7,
    )
    return completion.choices[0].message.content or "I could not generate a response."


def update_reward_score(text: str, reward: int) -> int:
    """
    Very simple reward logic:
    - +1 when input contains 'good'
    - -1 when input contains 'bad'
    """
    lowered = text.lower()
    if "good" in lowered:
        reward += 1
    elif "bad" in lowered:
        reward -= 1
    return reward


def get_model_name() -> str:
    """
    Allow model override from .env, otherwise use a safe default.
    """
    return os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")


def run_bot() -> None:
    load_dotenv()

    try:
        client = build_client()
    except ValueError as exc:
        print(f"Config error: {exc}")
        return

    model = get_model_name()
    reward = 0

    print("Simple AI Bot started. Type 'exit' to quit.")
    print(f"Using model: {model}")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Bot: Goodbye!")
            break

        if not user_input:
            print("Bot: Please type something so I can help.")
            continue

        try:
            response = generate_ai_response(client, user_input, model)
        except Exception as exc:  # Keeps assignment bot running even if API call fails.
            response = f"Sorry, I hit an API error: {exc}"

        reward = update_reward_score(user_input, reward)

        print(f"Bot: {response}")
        print(f"Reward Score: {reward}")


if __name__ == "__main__":
    run_bot()
