'''
Модуль визначення наміру (Intent Detection) користувача.
Реалізує класифікацію тексту запиту на основі ключових слів.

Підтримувані наміри:
    GREETING         - привітання
    FAREWELL         - прощання
    HELP             - запит довідки
    STORE_INFO       - інформація про магазин
    LIST_DEPARTMENTS - перелік відділів
    NAVIGATE         - навігація до відділу
    PRODUCT_SEARCH   - пошук товару (за замовчуванням)
'''


# Ключові слова для кожного наміру
INTENT_KEYWORDS = {
    'GREETING': {
        'uk': ['привіт', 'вітання', 'добрий день', 'добрий ранок', 'добрий вечір',
               'доброго', 'здравствуйте', 'вітаю', 'хай'],
        'en': ['hi', 'hello', 'hey', 'good morning', 'good afternoon',
               'good evening', 'greetings', 'howdy'],
    },
    'FAREWELL': {
        'uk': ['до побачення', 'бувай', 'прощавай', 'на все добре', 'виходжу', 'вихід', 'дякую'],
        'en': ['goodbye', 'bye', 'see you', 'farewell', 'exit', 'quit', 'thanks'],
    },
    'HELP': {
        'uk': ['допоможи', 'допоможіть', 'що вмієш', 'що можеш', 'можливості', 'команди', 'як користуватись'],
        'en': ['help', 'what can you do', 'commands', 'capabilities', 'how to use', 'options'],
    },
    'STORE_INFO': {
        'uk': ['години роботи', 'розклад', 'адреса', 'телефон', 'контакт',
               'де магазин', 'як доїхати', 'режим роботи', 'коли відкривається'],
        'en': ['hours', 'schedule', 'address', 'phone', 'contact',
               'where is the store', 'how to get there', 'working hours', 'when does it open'],
    },
    'LIST_DEPARTMENTS': {
        'uk': ['відділи', 'секції', 'зони', 'що є в магазині', 'список відділів',
               'всі відділи', 'структура магазину', 'схема магазину'],
        'en': ['departments', 'sections', 'zones', 'what is in the store',
               'all departments', 'store layout', 'store map'],
    },
    'NAVIGATE': {
        'uk': ['де знаходиться', 'де є', 'де купити', 'де можна знайти',
               'як пройти до', 'покажи де', 'знайди відділ', 'навігація',
               'де сантехніка', 'де інструмент', 'де електрика', 'де плитка',
               'де фарба', 'де двері', 'де вікна', 'де ламінат', 'де кабель',
               'де цегла', 'де цемент', 'де шпаклівка', 'де паркет', 'де сад',
               ' де '],
        'en': ['where is', 'where can i find', 'how to get to',
               'show me where', 'navigate to', 'location of', 'find department'],
    },
}


def detect_intent(text: str, lang: str = 'uk') -> str:
    '''
    Визначення наміру за ключовими словами.

    Алгоритм:
        1. Перебираємо наміри у визначеному порядку пріоритету.
        2. Для кожного наміру перевіряємо наявність ключових слів у тексті.
        3. Якщо ключове слово знайдено - повертаємо відповідний намір.
        4. Якщо жоден намір не знайдено - повертаємо PRODUCT_SEARCH.
    '''

    text_lower = text.lower()

    # Перевірка по кожному наміру (у порядку пріоритету)
    for intent, keywords_dict in INTENT_KEYWORDS.items():
        # Беремо ключові слова поточної мови + ключові слова іншої мови
        keywords = keywords_dict.get(lang, [])
        other_lang = 'en' if lang == 'uk' else 'uk'
        keywords += keywords_dict.get(other_lang, [])

        for keyword in keywords:
            if keyword in text_lower:
                print(f'[НАМІР] Ключове слово "{keyword}" → намір: {intent}')
                return intent

    # Жодного ключового слова не знайдено → пошук товару
    print('[НАМІР] Ключових слів не знайдено → намір: PRODUCT_SEARCH')
    return 'PRODUCT_SEARCH'