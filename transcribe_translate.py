# transcribe_translate.py
import os
import sys
import requests
from dotenv import load_dotenv
from faster_whisper import WhisperModel

# --- Настройка ---
load_dotenv()

DEEPL_API_KEY = os.getenv("DEEPL_API_KEY")
if not DEEPL_API_KEY:
    raise RuntimeError("❌ DEEPL_API_KEY не найден. Проверьте .env файл.")

# Для Free-аккаунта:
DEEPL_API_URL = "https://api-free.deepl.com/v2/translate"
# Для Pro: DEEPL_API_URL = "https://api.deepl.com/v2/translate"

def translate_text(text: str, target_lang: str = "RU", source_lang: str = "EN") -> str | None:
    """Переводит текст через DeepL API."""
    try:
        response = requests.post(
            DEEPL_API_URL,
            data={
                "auth_key": DEEPL_API_KEY,
                "text": text,
                "target_lang": target_lang,
                "source_lang": source_lang,
            },
            timeout=10,
        )
        response.raise_for_status()
        return response.json()["translations"][0]["text"]
    except Exception as e:
        print(f"⚠️ Ошибка перевода: {e}")
        return None

def transcribe_and_translate(audio_path: str):
    print(f"🎙️ Загружаем модель…")
    # Используем large-v3-turbo для баланса скорости/качества/пунктуации
    model = WhisperModel(
        "large-v3-turbo",
        device="auto",         # auto → cpu/cuda/metal
        compute_type="auto",   # auto → int8/float16 в зависимости от железа
    )

    print(f"📝 Транскрибация: {audio_path}")
    segments, info = model.transcribe(
        audio_path,
        language="en",            # фиксируем язык — улучшает пунктуацию и точность
        beam_size=5,
        word_timestamps=False,    # можно включить, если нужны детали
        # vad_filter=True,        # ← опционально: убирает паузы (требует ‘silero-vad’)
    )

    print(f"✅ Язык: {info.language} (вероятность: {info.language_probability:.2%})")
    print("-" * 60)

    for i, segment in enumerate(segments, 1):
        en_text = segment.text.strip()
        if not en_text:
            continue

        # Выводим оригинал (с таймкодом — удобно для отладки)
        start, end = segment.start, segment.end
        print(f"[{start:.1f}s → {end:.1f}s] EN: {en_text}")

        # Переводим
        ru_text = translate_text(en_text)
        if ru_text:
            print(f"→ RU: {ru_text}")
        else:
            print("→ RU: [не удалось перевести]")

        print()  # разделитель

# --- Запуск ---
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python transcribe_translate.py <путь_к_аудио.mp3>")
        sys.exit(1)

    audio_file = sys.argv[1]
    if not os.path.isfile(audio_file):
        print(f"❌ Файл не найден: {audio_file}")
        sys.exit(1)

    transcribe_and_translate(audio_file)