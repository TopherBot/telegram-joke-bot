# telegram-joke-bot

A tiny Python script that fetches a random joke from the Official Joke API and sends it to a Telegram chat via the Bot API.

## Setup

1. Create a Telegram bot via [@BotFather](https://t.me/BotFather) and obtain the `BOT_TOKEN`.
2. Get the `CHAT_ID` of the target chat (you can use @userinfobot).
3. Set the two values as environment variables `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`.
4. Install dependencies (Python 3.8+ is required):
   ```bash
   pip install -r requirements.txt
   ```
5. Run the script:
   ```bash
   python telegram_joke.py
   ```

The script will fetch a random joke and post it to the specified Telegram chat.

## Why tiny?

* Minimal files – only a README and one source file.
* Ideal for rapid prototyping and auto‑CI pipelines that need an instant Telegram alert.
* No external configuration files – everything is driven by environment variables.
