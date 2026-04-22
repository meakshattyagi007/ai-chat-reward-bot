# Simple AI Bot (Python + OpenRouter)

This project implements the assignment requirements:

- Takes user input continuously
- Generates AI response using an API model
- Prints response like a chatbot
- Simulates a reward system (`good` => +1, `bad` => -1)
- Runs until user types `exit`

## Tech Stack

- Python
- OpenRouter API (via OpenAI-compatible SDK)
- `python-dotenv` for environment variables
- `python-telegram-bot` for bonus Telegram bot

## Prerequisites

- Python 3.10+ installed
- An OpenRouter API key
- (Optional) A Telegram bot token from BotFather

## 1) Setup

### Create virtual environment

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
pip install -r requirements.txt
```

## 2) Configure OpenRouter key

Copy `.env.example` to `.env` and add your real key:

```powershell
Copy-Item .env.example .env
```

Then edit `.env`:

```env
OPENROUTER_API_KEY=your_real_openrouter_key
OPENROUTER_MODEL=openai/gpt-4o-mini
TELEGRAM_BOT_TOKEN=your_real_telegram_bot_token
```

You can change `OPENROUTER_MODEL` to any OpenRouter model you prefer.

## 3) Run

```powershell
python bot.py
```

### Easiest way on Windows

Just double-click:

- `run_bot.bat` for terminal bot
- `run_telegram.bat` for Telegram bot

These scripts auto-create `.venv`, install `requirements.txt`, and start the bot.

## Example interaction

```text
Simple AI Bot started. Type 'exit' to quit.
Using model: openai/gpt-4o-mini
You: hello
Bot: Hi! How can I help you today?
Reward Score: 0
You: this is good
Bot: Great to hear that. What would you like to do next?
Reward Score: 1
You: exit
Bot: Goodbye!
```

## Optional Bonus: Telegram Bot

### Add Telegram token

Create your bot with BotFather on Telegram, then place token in `.env`:

```env
TELEGRAM_BOT_TOKEN=your_real_telegram_bot_token
```

### Run Telegram bot

```powershell
python telegram_bot.py
```

Then open Telegram and message your bot.

The Telegram bot includes a small per-user memory window so replies stay context-aware.

## Project Structure

- `bot.py` - terminal chatbot for assignment core requirements
- `telegram_bot.py` - bonus Telegram chatbot using OpenRouter
- `requirements.txt` - Python dependencies
- `.env.example` - environment variable template


