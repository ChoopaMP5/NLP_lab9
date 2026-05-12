'''
Модуль перетворення голосового питання користувача на текст (Speech-to-Text).
Реалізує захоплення аудіосигналу з мікрофону та розпізнавання мовлення
через Google Speech Recognition API.
'''

import speech_recognition as sr
import warnings
warnings.filterwarnings('ignore')


# Ініціалізація розпізнавача
recognizer = sr.Recognizer()


def record_and_recognize(language: str = 'uk-UA',
                          timeout: int = 10,
                          phrase_limit: int = 30) -> str:
    '''
    Захоплення голосового питання з мікрофону та його розпізнавання у текст.

    Послідовність операцій:
        1. Відкриття аудіопотоку з мікрофону.
        2. Калібрування рівня фонового шуму (1 секунда).
        3. Запис голосового сигналу.
        4. Розпізнавання тексту через Google STT API.
    '''

    print('\n[STT] Говоріть... (очікую питання)')

    try:
        with sr.Microphone() as source:
            # Калібрування рівня фонового шуму протягом 1 секунди
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print('[STT] Мікрофон готовий. Задайте питання.')

            # Захоплення голосового сигналу
            audio = recognizer.listen(
                source,
                timeout=timeout,
                phrase_time_limit=phrase_limit
            )
            print('[STT] Аудіо зафіксовано. Розпізнавання...')

        # Виклик Google Speech Recognition API
        text = recognizer.recognize_google(audio, language=language)
        print(f'[STT] Розпізнаний текст: "{text}"')
        return text

    except sr.WaitTimeoutError:
        print('[STT] Час очікування вичерпано. Спробуйте ще раз.')
        return ''

    except sr.UnknownValueError:
        print('[STT] Не вдалося розпізнати мовлення. Говоріть чіткіше.')
        return ''

    except sr.RequestError as e:
        print(f'[STT] Помилка з\'єднання з Google STT API: {e}')
        return ''

    except Exception as e:
        print(f'[STT] Непередбачена помилка: {e}')
        return ''