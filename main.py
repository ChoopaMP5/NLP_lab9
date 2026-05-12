'''
Предмет: Аналіз та обробка природної мови (NLP).
Лабораторна робота №9. Проектний практикум з процесів обробки природньої мови.
Виконав: Пакуляк Олександр
Варіант 6.

Інтерактивний програмний застосунок "Довідник покупця"
для супермаркету будівельних матеріалів "БудМаркет".

Функціонал:
  - Зустріч покупця та привітання при вході.
  - Навігація по відділах магазину (Зони А–З).
  - Пошук товарів методом TF-IDF + косинусна подібність.
  - Виведення цін, описів та розташування товарів.
  - Інформація про магазин (адреса, години роботи, телефон).
  - Двомовна підтримка: українська та англійська.
  - Голосовий ввід (Google STT) та голосовий вивід (gTTS).
  - Визначення наміру покупця (Intent Detection).
  - Збереження журналу сесії.
'''

import os
import warnings
from datetime import datetime
warnings.filterwarnings('ignore')

from text_preprocessor  import preprocess_text
from language_detector  import detect_language
from intent_detector    import detect_intent
from response_builder   import build_response
from speech_to_text     import record_and_recognize
from tts_speaker        import speak


# Налаштування
DEFAULT_LANG = 'uk' # мова за замовчуванням
TTS_ENABLED  = True # синтез голосової відповіді
RESULTS_DIR  = 'results' # директорія журналів


# Допоміжні функції
def print_banner(lang: str = 'uk') -> None:
    '''
    Виведення привітального банеру та меню команд.
    '''

    if lang == 'uk':
        print('\n' + '=' * 65)
        print('  Лабораторна робота №9.')
        print('  Тема: Проектний практикум з процесів обробки природньої мови.')
        print('  Довідник покупця - Будівельний супермаркет "БудМаркет"')
        print('=' * 65)
        print('  Команди управління:')
        print('    /voice   → голосове питання (Google STT)')
        print('    /uk      → переключити на українську мову')
        print('    /en      → switch to English language')
        print('    /tts     → увімкнути / вимкнути голосові відповіді')
        print('    /help    → довідка про можливості')
        print('    stop     → завершити роботу')
        print('=' * 65)
    else:
        print('\n' + '=' * 65)
        print('  Lab Work #9.')
        print('  Topic: Project Workshop on Natural Language Processing.')
        print('  Buyer\'s guide - BudMarket Building Superstore')
        print('=' * 65)
        print('  Commands:')
        print('    /voice   → voice input (Google STT)')
        print('    /uk      → switch to Ukrainian')
        print('    /en      → switch to English')
        print('    /tts     → toggle voice responses')
        print('    /help    → show help')
        print('    stop     → exit')
        print('=' * 65)


def save_session_log(log_entries: list,
                     results_dir: str = RESULTS_DIR) -> None:
    '''
    Збереження журналу сесії у текстовий файл.
    '''

    os.makedirs(results_dir, exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    log_path  = os.path.join(results_dir, f'session_log_{timestamp}.txt')

    try:
        with open(log_path, 'w', encoding='utf-8') as f:
            f.write('Журнал сесії - Довідник покупця "БудМаркет"\n')
            f.write(f'Дата сесії: {datetime.now().strftime("%d.%m.%Y %H:%M:%S")}\n')
            f.write('=' * 60 + '\n\n')

            for i, entry in enumerate(log_entries, 1):
                f.write(f'[{i}] Час: {entry["time"]}  |  Мова: {entry["lang"].upper()}'
                        f'  |  Намір: {entry["intent"]}\n')
                f.write(f'Запит  : {entry["query"]}\n')
                f.write(f'Відповідь:\n{entry["response"]}\n')
                f.write('-' * 60 + '\n\n')

            f.write(f'Всього звернень: {len(log_entries)}\n')

        print(f'\n[ЖУРНАЛ] Сесію збережено: {log_path}')

    except Exception as e:
        print(f'[ЖУРНАЛ] Помилка збереження: {e}')


def print_summary(log_entries: list) -> None:
    '''
    Підсумкова статистика сесії.
    '''

    print('\n' + '=' * 65)
    print('  Підсумок Сесії')
    print('=' * 65)
    print(f'  Всього запитів оброблено : {len(log_entries)}')

    if log_entries:
        # Підрахунок запитів за наміром
        from collections import Counter
        intent_counts = Counter(e['intent'] for e in log_entries)
        print('  Розподіл за наміром:')
        for intent, count in intent_counts.most_common():
            print(f'    {intent:<20} : {count}')

        # Підрахунок запитів за мовою
        lang_counts = Counter(e['lang'] for e in log_entries)
        print('  Розподіл за мовою:')
        for lang, count in lang_counts.items():
            label = 'Українська' if lang == 'uk' else 'English'
            print(f'    {label:<20} : {count}')

    print('=' * 65)


# Головна функція
def run_assistant() -> None:
    '''
    Головна функція інтерактивного довідника покупця.

    Конвеєр обробки запиту:
        Введення (текст / голос)
            → Визначення мови
            → Препроцесинг тексту (токенізація, лематизація)
            → Визначення наміру (Intent Detection)
            → Формування відповіді (пошук / навігація / шаблон)
            → Виведення тексту до консолі
            → Синтез голосової відповіді (TTS)
            → Збереження у журнал сесії
    '''

    lang        = DEFAULT_LANG
    tts_enabled = TTS_ENABLED
    session_log = []

    # Виведення банеру
    print_banner(lang)

    # Автоматичне привітання покупця при старті
    greeting_response = build_response('GREETING', '', lang)
    print(f'[Довідник]:\n{greeting_response}')
    print('─' * 65)

    if tts_enabled:
        speak(greeting_response, lang=lang)

    # Підказка після привітання
    hint = 'Введіть запит або /help для довідки:' if lang == 'uk' else 'Enter your query or /help for help:'
    print(f'\n{hint}')

    # Основний цикл діалогу
    while True:

        prompt = '\n[Ви]: ' if lang == 'uk' else '\n[You]: '
        user_input = input(prompt).strip()

        # Порожній ввід
        if not user_input:
            tip = 'Введіть запит або /help' if lang == 'uk' else 'Enter a query or /help'
            print(tip)
            continue

        # Системні команди
        # Вихід
        if user_input.lower() in ('stop', 'стоп', 'exit', 'вихід', 'q'):
            farewell = build_response('FAREWELL', '', lang)
            print(f'\n[Довідник]:\n{farewell}')
            if tts_enabled:
                speak(farewell, lang=lang)
            break

        # Переключення мови на українську
        if user_input.lower() == '/uk':
            lang = 'uk'
            print('[СИСТЕМА] Мову переключено на Українську.')
            print_banner(lang)
            continue

        # Переключення мови на англійську
        if user_input.lower() == '/en':
            lang = 'en'
            print('[SYSTEM] Language switched to English.')
            print_banner(lang)
            continue

        # Голосовий ввід
        if user_input.lower() == '/voice':
            stt_lang = 'uk-UA' if lang == 'uk' else 'en-US'
            voice_text = record_and_recognize(language=stt_lang)
            if not voice_text:
                msg = 'Голосовий запит не розпізнано.' if lang == 'uk' \
                      else 'Voice input not recognized.'
                print(msg)
                continue
            user_input = voice_text
            print(f'[STT] Розпізнаний запит: "{user_input}"')

        # Увімкнення / вимкнення TTS
        if user_input.lower() == '/tts':
            tts_enabled = not tts_enabled
            status = ('увімкнено' if tts_enabled else 'вимкнено') if lang == 'uk' \
                     else ('enabled' if tts_enabled else 'disabled')
            msg = f'[СИСТЕМА] Голосові відповіді {status}.' if lang == 'uk' \
                  else f'[SYSTEM] Voice responses {status}.'
            print(msg)
            continue

        # Довідка через команду
        if user_input.lower() in ('/help', '/допомога'):
            user_input = 'допоможи' if lang == 'uk' else 'help'

        # Основний конвеєр обробки запиту
        query_time = datetime.now().strftime('%H:%M:%S')

        # Визначення мови запиту
        detected_lang = detect_language(user_input)
        active_lang   = detected_lang

        # Препроцесинг (токенізація, лематизація)
        preprocessed = preprocess_text(user_input)

        # Визначення наміру
        intent = detect_intent(user_input, lang=active_lang)

        # Формування відповіді
        response = build_response(intent, user_input, lang=active_lang)

        # Виведення текстової відповіді
        label = '[Довідник]' if active_lang == 'uk' else '[Guide]'
        print(f'\n{"─" * 65}')
        print(f'{label}:\n{response}')
        print(f'{"─" * 65}')

        # Синтез голосової відповіді (TTS)
        if tts_enabled:
            speak(response, lang=active_lang)

        # Збереження у журнал сесії
        session_log.append({
            'time'    : query_time,
            'lang'    : active_lang,
            'intent'  : intent,
            'query'   : user_input,
            'response': response,
        })

    # Завершення сесії
    print_summary(session_log)

    if session_log:
        save_session_log(session_log)

    print('\n' + '=' * 65)
    print('  Роботу довідника успішно завершено!')
    print('=' * 65 + '\n')


if __name__ == '__main__':
    run_assistant()