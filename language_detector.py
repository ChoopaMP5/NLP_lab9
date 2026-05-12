'''
Модуль визначення мови вхідного тексту.
Реалізує алгоритм на основі підрахунку кириличних і латинських символів.
'''

import re


def detect_language(text: str) -> str:
    '''
    Визначення мови тексту за наявністю кириличних та латинських символів.

    Алгоритм:
        1. Підраховуємо кількість кириличних символів у рядку.
        2. Підраховуємо кількість латинських символів у рядку.
        3. Якщо латинських більше → мова 'en', інакше → 'uk'.
    '''

    cyrillic_count = len(re.findall(r'[а-яёіїєґА-ЯЁІЇЄҐ]', text))
    latin_count    = len(re.findall(r'[a-zA-Z]', text))

    lang = 'en' if latin_count > cyrillic_count else 'uk'

    print(f'[МОВА] Кирилиця: {cyrillic_count}, Латиниця: {latin_count} → мова: {lang.upper()}')
    return lang