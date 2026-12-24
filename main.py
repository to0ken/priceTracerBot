import requests
import time
import csv
import os
from datetime import datetime

# --- НАСТРОЙКИ ---
TARGET_PRICE = 45000.0
CHECK_INTERVAL = 60  # Проверка цены каждые 60 секунд
REPORT_INTERVAL = 10  # Отчет каждые 10 проверок (раз в 10 минут)
CSV_FILE = "prices.csv"

TELEGRAM_BOT_TOKEN = "9066400000:AAEW5oAnJcFjH7YrECs-yBIXjWW8HFyyyyy"
TELEGRAM_CHAT_ID = "6742000000"


# -----------------

def get_crypto_price():
    url = "https://api.coinbase.com/v2/prices/BTC-USD/spot"
    try:
        response = requests.get(url)
        data = response.json()
        return float(data['data']['amount'])
    except Exception as e:
        print(f"Ошибка API: {e}")
        return None


def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": text, "parse_mode": "HTML"}
    try:
        response = requests.post(url, json=payload)
        if not response.json().get("ok"):
            print(f"Ошибка Telegram: {response.json()}")
    except Exception as e:
        print(f"Ошибка сети: {e}")


def save_to_csv(price):
    file_exists = os.path.isfile(CSV_FILE)
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["time", "price"])
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), price])


def send_mini_report(prices_list):
    """Формирует и отправляет текстовую сводку."""
    last_price = prices_list[-1]
    min_price = min(prices_list)
    max_price = max(prices_list)
    avg_price = sum(prices_list) / len(prices_list)

    # Используем HTML для красивого форматирования в Telegram
    text = (
        f" <b>Мини-отчет за последние {len(prices_list)} минут</b>\n\n"
        f" Текущая: <b>${last_price:,.2f}</b>\n"
        f" Минимум: ${min_price:,.2f}\n"
        f" Максимум: ${max_price:,.2f}\n"
        f" Средняя: ${avg_price:,.2f}"
    )
    send_telegram_message(text)


def main():
    print(" Трекер запущен.")
    send_telegram_message(" Трекер запущен! Жду первых данных...")

    recent_prices = []  # Список для хранения цен между отчетами

    while True:
        current_price = get_crypto_price()

        if current_price is not None:
            print(f" Цена: ${current_price:,.2f}")
            save_to_csv(current_price)
            recent_prices.append(current_price)

            # Проверяем целевую цену
            if current_price <= TARGET_PRICE:
                msg = f" ЦЕЛЬ ДОСТИГНТА!\nЦена: ${current_price:,.2f}"
                send_telegram_message(msg)
                # break  # Можно раскомментировать, если нужно остановить

            # Проверяем, пора ли слать отчет
            if len(recent_prices) >= REPORT_INTERVAL:
                send_mini_report(recent_prices)
                recent_prices.clear()  # Очищаем список для следующего периода
        else:
            print("⚠ Не удалось получить цену")

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()
