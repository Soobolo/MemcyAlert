import os
import requests
import time
import telebot

# Get environment variables
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHANNEL_ID = os.environ.get("CHANNEL_ID")

bot = telebot.TeleBot(TELEGRAM_TOKEN)

def get_new_coins():
    try:
        url = "https://api.coingecko.com/api/v3/coins/list"
        response = requests.get(url)
        data = response.json()
        return data[:5]  # get only first 5 for testing
    except Exception as e:
        print(f"Error fetching coins: {e}")
        return []

def scam_check(coin):
    # Dummy scam filter for now (we'll upgrade later)
    if "test" in coin['id'].lower():
        return "❌ Risky"
    return "✅ Looks Legit"

def send_alert(coin):
    risk = scam_check(coin)
    message = f"🚀 New Coin Detected: {coin['name']} ({coin['symbol']})\nRisk: {risk}"
    bot.send_message(CHANNEL_ID, message)

def main():
    print("MemcyAlert Bot Running...")
    while True:
        coins = get_new_coins()
        for coin in coins:
            send_alert(coin)
        time.sleep(3600)  # Check every hour

if __name__ == "__main__":
    main()
