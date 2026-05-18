import os
import sys
import json
import urllib.request

JOKE_API_URL = "https://official-joke-api.appspot.com/random_joke"

def fetch_joke():
    try:
        with urllib.request.urlopen(JOKE_API_URL) as resp:
            data = json.load(resp)
            return f"{data['setup']}\n{data['punchline']}"
    except Exception as e:
        sys.stderr.write(f"Failed to fetch joke: {e}\n")
        sys.exit(1)

def send_telegram_message(token, chat_id, text):
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML"
    }
    data = json.dumps(payload).encode('utf-8')
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            result = json.load(resp)
            if not result.get('ok'):
                raise RuntimeError(result.get('description', 'Unknown error'))
    except Exception as e:
        sys.stderr.write(f"Failed to send Telegram message: {e}\n")
        sys.exit(1)

def main():
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    if not token or not chat_id:
        sys.stderr.write('Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID environment variables before running.\n')
        sys.exit(1)
    joke = fetch_joke()
    send_telegram_message(token, chat_id, joke)
    print('✅ Joke sent to Telegram successfully.')

if __name__ == "__main__":
    main()
