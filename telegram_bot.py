import os
from collections import defaultdict, deque
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

MAX_TURNS = 6


def build_openrouter_client() -> OpenAI:
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY is missing in environment or .env.")

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )


def get_model_name() -> str:
    return os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")


def generate_ai_response(
    client: OpenAI, user_text: str, model: str, history: list[dict[str, str]]
) -> str:
    completion = client.chat.completions.create(
        model=model,
        messages=history
        + [
            {
                "role": "system",
                "content": "You are a friendly and helpful Telegram assistant.",
            },
            {"role": "user", "content": user_text},
        ],
        temperature=0.7,
    )
    return completion.choices[0].message.content or "I could not generate a response."


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Hi! I am your AI Telegram bot.\nSend me any message and I will reply."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Use /start to begin, then just chat with me.")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.message
    if not message or not message.text:
        return

    client: OpenAI = context.application.bot_data["openrouter_client"]
    model: str = context.application.bot_data["model_name"]
    user_histories: dict[int, deque[dict[str, str]]] = context.application.bot_data[
        "user_histories"
    ]
    user_id = message.from_user.id if message.from_user else message.chat_id
    history = list(user_histories[user_id])

    try:
        response = generate_ai_response(client, message.text, model, history)
    except Exception as exc:
        response = f"API error: {exc}"
    else:
        user_histories[user_id].append({"role": "user", "content": message.text})
        user_histories[user_id].append({"role": "assistant", "content": response})

    await message.reply_text(response)


def main() -> None:
    load_dotenv()

    telegram_token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not telegram_token:
        raise ValueError("TELEGRAM_BOT_TOKEN is missing in environment or .env.")

    openrouter_client = build_openrouter_client()
    model = get_model_name()

    app = Application.builder().token(telegram_token).build()
    app.bot_data["openrouter_client"] = openrouter_client
    app.bot_data["model_name"] = model
    app.bot_data["user_histories"] = defaultdict(
        lambda: deque(maxlen=MAX_TURNS * 2)
    )

    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print(f"Telegram bot running with model: {model}")
    app.run_polling()


if __name__ == "__main__":
    main()
