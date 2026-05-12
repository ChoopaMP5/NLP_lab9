'''
Модуль формування текстових відповідей довідника покупця.
Генерує відповіді українською або англійською мовою
залежно від визначеного наміру та результатів пошуку.
'''

from store_database  import STORE_INFO, DEPARTMENTS
from product_search  import search_product, find_department_by_keyword, get_all_departments


# Шаблони відповідей
RESPONSES = {
    'GREETING': {
        'uk': (
            'Вітаємо у будівельному супермаркеті "БудМаркет"!\n'
            'Я - ваш інтерактивний довідник покупця.\n\n'
            'Я можу допомогти вам:\n'
            '  • знайти потрібний товар\n'
            '  • навігувати по відділах магазину\n'
            '  • дізнатися ціни та розташування товарів\n'
            '  • отримати інформацію про магазин\n\n'
            'Задайте питання текстом або голосом!'
        ),
        'en': (
            'Welcome to BudMarket Building Superstore!\n'
            'I am your interactive buyer\'s guide.\n\n'
            'I can help you:\n'
            '  • find the right product\n'
            '  • navigate store departments\n'
            '  • check prices and product locations\n'
            '  • get general store information\n\n'
            'Ask your question by text or voice!'
        ),
    },
    'FAREWELL': {
        'uk': (
            'Дякуємо за відвідування "БудМаркет"! 👋\n'
            'Гарних покупок та вдалого будівництва!\n'
            'До зустрічі!'
        ),
        'en': (
            'Thank you for visiting BudMarket! 👋\n'
            'Happy shopping and good luck with your project!\n'
            'See you again!'
        ),
    },
    'HELP': {
        'uk': (
            'Я - довідник покупця "БудМаркет". Ось що я вмію:\n\n'
            '  🔍 Пошук товарів     -- напишіть назву товару (напр.: "перфоратор", "плитка")\n'
            '  🗺 Навігація         -- "де знаходиться сантехніка?" або "де купити кабель?"\n'
            '  📋 Відділи           -- "покажи всі відділи" або "які є секції?"\n'
            '  ℹ️ Магазин           -- "адреса магазину", "години роботи"\n'
            '  🎤 Голосовий режим   -- введіть /voice і задайте питання голосом\n'
            '  🌐 Зміна мови        -- /uk або /en\n'
            '  ❌ Вихід             -- введіть stop або стоп'
        ),
        'en': (
            'I am the BudMarket buyer\'s guide. Here is what I can do:\n\n'
            '  🔍 Product search    -- type a product name (e.g.: "drill", "tiles")\n'
            '  🗺 Navigation        -- "where is the plumbing section?" or "where can I find cables?"\n'
            '  📋 Departments       -- "show all departments" or "what sections are there?"\n'
            '  ℹ️ Store info        -- "store address", "opening hours"\n'
            '  🎤 Voice mode        -- type /voice and ask your question by voice\n'
            '  🌐 Language switch   -- /uk or /en\n'
            '  ❌ Exit              -- type stop'
        ),
    },
    'STORE_INFO_TEMPLATE': {
        'uk': (
            'ℹ️  Інформація про магазин "{name}":\n\n'
            '  📍  Адреса       : {address}\n'
            '  🕐 Графік роботи: {hours}\n'
            '  📞 Телефон      : {phone}\n'
            '  📐 Площа        : {area}'
        ),
        'en': (
            'ℹ️  Store information - {name}:\n\n'
            '  📍  Address        : {address}\n'
            '  🕐 Working hours  : {hours}\n'
            '  📞 Phone          : {phone}\n'
            '  📐 Area           : {area}'
        ),
    },
    'DEPT_HEADER': {
        'uk': '🗺  Відділи магазину "БудМаркет":\n',
        'en': '🗺  BudMarket store departments:\n',
    },
    'DEPT_ITEM': {
        'uk': '  {zone} - {name}  ({shelves})',
        'en': '  {zone} - {name}  ({shelves})',
    },
    'NAV_FOUND': {
        'uk': '🗺  Відділ "{name}" знаходиться у {zone} ({shelves}).',
        'en': '🗺  The "{name}" department is located in {zone} ({shelves}).',
    },
    'NAV_NOT_FOUND': {
        'uk': '❓ На жаль, відповідного відділу не знайдено.\nСпробуйте уточнити запит або введіть "всі відділи" щоб переглянути список.',
        'en': '❓ Sorry, no matching department was found.\nTry rephrasing your query or type "all departments" to see the full list.',
    },
    'PRODUCT_HEADER': {
        'uk': '🔍 Результати пошуку за запитом "{query}":\n',
        'en': '🔍 Search results for "{query}":\n',
    },
    'PRODUCT_ITEM': {
        'uk': (
            '  ─────────────────────────────\n'
            '  📦 {name}\n'
            '  💰  Ціна: {price}\n'
            '  📝 {desc}\n'
            '  📍  Відділ: {dept_name}  ({zone}, {shelves})'
        ),
        'en': (
            '  ─────────────────────────────\n'
            '  📦 {name}\n'
            '  💰  Price: {price}\n'
            '  📝 {desc}\n'
            '  📍  Department: {dept_name}  ({zone}, {shelves})'
        ),
    },
    'PRODUCT_NOT_FOUND': {
        'uk': (
            '❓ На жаль, за запитом "{query}" нічого не знайдено.\n'
            'Спробуйте:\n'
            '  • уточнити назву товару\n'
            '  • переглянути відділи ("покажи всі відділи")\n'
            '  • запитати голосом (/voice)'
        ),
        'en': (
            '❓ Sorry, no results found for "{query}".\n'
            'Try:\n'
            '  • rephrasing the product name\n'
            '  • browsing departments ("show all departments")\n'
            '  • asking by voice (/voice)'
        ),
    },
    'UNKNOWN': {
        'uk': (
            '🤔 Не зрозумів запит. Спробуйте перефразувати.\n'
            'Введіть /help щоб переглянути список можливостей.'
        ),
        'en': (
            '🤔 I did not understand the request. Please try rephrasing.\n'
            'Type /help to see the list of capabilities.'
        ),
    },
}


# Функція отримання назви відділу
def _get_dept_info(dept_id: str, lang: str) -> dict:
    '''
    Повертає інформацію про відділ за його ідентифікатором.
    '''
    dept = DEPARTMENTS.get(dept_id, {})
    return dept.get(lang, dept.get('uk', {'name': dept_id, 'zone': '-', 'shelves': '-'}))


# Головна функція формування відповіді
def build_response(intent: str, query: str, lang: str = 'uk') -> str:
    '''
    Формування текстової відповіді відповідно до визначеного наміру.

    Алгоритм:
        GREETING        → повертаємо шаблон привітання
        FAREWELL        → повертаємо шаблон прощання
        HELP            → повертаємо шаблон довідки
        STORE_INFO      → заповнюємо шаблон даними з STORE_INFO
        LIST_DEPARTMENTS→ будуємо список усіх відділів
        NAVIGATE        → шукаємо відділ за ключовими словами
        PRODUCT_SEARCH  → TF-IDF пошук + форматування результату
    '''

    r = RESPONSES

    # Привітання
    if intent == 'GREETING':
        return r['GREETING'][lang]

    # Прощання
    if intent == 'FAREWELL':
        return r['FAREWELL'][lang]

    # Довідка
    if intent == 'HELP':
        return r['HELP'][lang]

    # Інформація про магазин
    if intent == 'STORE_INFO':
        info = STORE_INFO.get(lang, STORE_INFO['uk'])
        return r['STORE_INFO_TEMPLATE'][lang].format(**info)

    # Список відділів
    if intent == 'LIST_DEPARTMENTS':
        lines  = [r['DEPT_HEADER'][lang]]
        depts  = get_all_departments(lang)
        for dept in depts:
            lines.append(r['DEPT_ITEM'][lang].format(**dept))
        return '\n'.join(lines)

    # Навігація до відділу
    if intent == 'NAVIGATE':
        dept = find_department_by_keyword(query, lang)
        if dept:
            return r['NAV_FOUND'][lang].format(**dept)
        results = search_product(query, lang, top_n=1)
        if results:
            prod     = results[0]
            dept_info = _get_dept_info(prod['dept'], lang)
            return r['NAV_FOUND'][lang].format(**dept_info)
        return r['NAV_NOT_FOUND'][lang]

    # Пошук товару
    if intent == 'PRODUCT_SEARCH':
        results = search_product(query, lang, top_n=3)
        if not results:
            return r['PRODUCT_NOT_FOUND'][lang].format(query=query)

        lines = [r['PRODUCT_HEADER'][lang].format(query=query)]
        for prod in results:
            dept_info = _get_dept_info(prod['dept'], lang)
            lines.append(r['PRODUCT_ITEM'][lang].format(
                name      = prod['name'],
                price     = prod['price'],
                desc      = prod['desc'],
                dept_name = dept_info.get('name', '-'),
                zone      = dept_info.get('zone', '-'),
                shelves   = dept_info.get('shelves', '-'),
            ))
        return '\n'.join(lines)

    # Невідомий намір
    return r['UNKNOWN'][lang]