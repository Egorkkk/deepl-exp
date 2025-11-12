import os
import requests
from dotenv import load_dotenv

load_dotenv()  # загружает переменные из .env

API_KEY = os.getenv("DEEPL_API_KEY")
if not API_KEY:
    raise ValueError("❌ DEEPL_API_KEY не найден. Проверьте .env файл.")

# Для бесплатного аккаунта:
API_URL = "https://api-free.deepl.com/v2/translate"
# Для Pro-аккаунта — замените на: "https://api.deepl.com/v2/translate"

data = {
    "auth_key": API_KEY,
    "text": "Hello, world!",
    "target_lang": "RU"
}

response = requests.post(API_URL, data=data)

if response.status_code == 200:
    result = response.json()
    print("✅ Перевод:", result["translations"][0]["text"])
else:
    print(f"❌ Ошибка {response.status_code}: {response.text}")