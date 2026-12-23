import os
import requests

# Настройки
BOT_TOKEN = os.getenv('BOT_TOKEN')
CHAT_ID = os.getenv('CHAT_ID')

def get_weather():
    try:
        res = requests.get('https://wttr.in/Tyumen?format=3')
        return res.text.strip()
    except Exception as e:
        return f"Ошибка погоды: {e}"

def get_currency():
    try:
        res = requests.get('https://open.er-api.com/v8/latest/USD')
        data = res.json()
        usd_rub = data['rates']['RUB']
        return f"1 USD = {usd_rub:.2f} RUB"
    except Exception as e:
        return f"Ошибка курса: {e}"

def send_message():
    weather = get_weather()
    currency = get_currency()
    text = f"Доброе утро!\n\n{weather}\n{currency}"
    
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        'chat_id': CHAT_ID,
        'text': text
    }
    requests.post(url, json=payload)

if __name__ == '__main__':
    send_message()
