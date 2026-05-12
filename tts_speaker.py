'''
Модуль синтезу та відтворення голосової відповіді (Text-to-Speech).
Перетворює текстову відповідь довідника на аудіосигнал
засобами бібліотеки gTTS (Google Text-to-Speech).
'''

import os
import platform
from datetime import datetime
from gtts import gTTS
import warnings
warnings.filterwarnings('ignore')


# Директорія для збереження синтезованих MP3-файлів
DEFAULT_SAVE_DIR = 'data_audio_speech'


def synthesize_speech(text: str,
                       lang: str = 'uk',
                       save_dir: str = DEFAULT_SAVE_DIR,
                       slow: bool = False) -> str:
    '''
    Синтез мовлення з тексту відповіді довідника засобами gTTS.

    Послідовність:
        1. Формування унікального імені файлу.
        2. Очищення тексту від службових символів.
        3. Синтез аудіо через Google TTS API.
        4. Збереження результату у MP3-файл.
    '''

    os.makedirs(save_dir, exist_ok=True)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    mp3_path  = os.path.join(save_dir, f'response_{timestamp}.mp3')

    # Очищення тексту від емодзі та службових символів для TTS
    import re
    clean_text = re.sub(r'[^\w\s,.:!?«»\-()\'\"]+', ' ', text, flags=re.UNICODE)
    clean_text = re.sub(r'\s+', ' ', clean_text).strip()

    # Обрізання до розумної довжини
    tts_text = clean_text[:1500] if len(clean_text) > 1500 else clean_text

    try:
        print(f'[TTS] Синтез мовлення... (мова: {lang})')

        # Синтез тексту через Google TTS API
        tts = gTTS(text=tts_text, lang=lang, slow=slow)
        tts.save(mp3_path)

        print(f'[TTS] Голосову відповідь збережено: {mp3_path}')
        return mp3_path

    except Exception as e:
        print(f'[TTS] Помилка синтезу мовлення: {e}')
        return ''


def play_audio(mp3_path: str) -> None:
    '''
    Відтворення синтезованого MP3-файлу засобами операційної системи.
    '''

    if not mp3_path or not os.path.exists(mp3_path):
        print('[TTS] Аудіофайл не знайдено. Відтворення скасовано.')
        return

    try:
        current_os = platform.system()

        if current_os == 'Windows':
            os.system(f'start "" "{mp3_path}"')

        print(f'[TTS] Відтворення: {mp3_path}')

    except Exception as e:
        print(f'[TTS] Помилка відтворення: {e}')


def speak(text: str, lang: str = 'uk') -> None:
    '''
    Головна функція модуля TTS.
    Виконує синтез мовлення та його відтворення.
    '''

    mp3_path = synthesize_speech(text, lang=lang)

    if mp3_path:
        play_audio(mp3_path)