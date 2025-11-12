# DeepL + Whisper Translation Pipeline

Эксперимент: YouTube → аудио → STT (faster-whisper) → перевод (DeepL) → [TTS]

## Установка
```bash
git clone ...
cd deepl-whisper-pipe
python -m venv venv
source venv/bin/activate   # или venv\Scripts\activate в Windows
pip install -r requirements.txt