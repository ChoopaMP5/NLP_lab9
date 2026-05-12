'''
Модуль пошуку товарів та навігації по відділах магазину.
Реалізує пошук на основі косинусної подібності TF-IDF векторів.
'''

import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

from store_database import PRODUCTS, DEPARTMENTS


def _build_product_corpus(lang: str) -> tuple:
    '''
    Формування корпусу текстів товарів для побудови TF-IDF матриці.
    '''

    products = PRODUCTS.get(lang, PRODUCTS['uk'])
    corpus   = [f"{p['name']} {p['desc']}" for p in products]

    return corpus, products


def search_product(query: str, lang: str = 'uk', top_n: int = 3) -> list:
    '''
    Пошук товарів за текстовим запитом методом TF-IDF + косинусна подібність.

    Алгоритм:
        1. Очищення запиту від лапок та службових слів навігації.
        2. Будуємо TF-IDF матрицю корпусу товарів.
        3. Перетворюємо запит у TF-IDF вектор.
        4. Обчислюємо косинусну подібність між вектором запиту
           та кожним рядком матриці товарів.
        5. Повертаємо top_n товарів з найвищою подібністю.
    '''

    # Очищення запиту: видалення лапок, знаків питання, службових слів
    clean_query = re.sub(r'[\"\'«»?!]', '', query)
    clean_query = re.sub(
        r'\b(де|який|яка|яке|які|що|скільки|чи|є|знайди|покажи|потрібен|потрібна|потрібно)\b',
        '', clean_query, flags=re.IGNORECASE
    )
    clean_query = re.sub(r'\s+', ' ', clean_query).strip()

    if not clean_query:
        clean_query = query

    corpus, products = _build_product_corpus(lang)

    # Побудова TF-IDF матриці
    vectorizer = TfidfVectorizer(
        analyzer='char_wb',
        ngram_range=(2, 4),
        sublinear_tf=True
    )

    # Додаємо запит до корпусу для єдиного простору ознак
    all_texts = corpus + [clean_query]
    tfidf_matrix = vectorizer.fit_transform(all_texts)

    # Вектор запиту - останній рядок матриці
    query_vec   = tfidf_matrix[-1]
    corpus_vecs = tfidf_matrix[:-1]

    # Обчислення косинусної подібності
    similarities = cosine_similarity(query_vec, corpus_vecs).flatten()

    # Сортування за спаданням подібності
    top_indices = np.argsort(similarities)[::-1][:top_n]

    results = []
    for idx in top_indices:
        if similarities[idx] > 0.01: # поріг мінімальної подібності
            product = products[idx].copy()
            product['similarity'] = round(float(similarities[idx]), 4)
            results.append(product)

    print(f'[ПОШУК] Запит: "{clean_query}" | Знайдено: {len(results)} товар(ів)')
    return results


def find_department_by_keyword(query: str, lang: str = 'uk') -> dict | None:
    '''
    Пошук відділу магазину за ключовими словами у запиті.
    '''

    query_lower = query.lower()
    other_lang  = 'en' if lang == 'uk' else 'uk'

    for dept_id, dept_data in DEPARTMENTS.items():
        keywords = dept_data.get(f'keywords_{lang}', []) + \
                   dept_data.get(f'keywords_{other_lang}', [])

        for keyword in keywords:
            if keyword in query_lower:
                info = dept_data.get(lang, dept_data.get('uk'))
                print(f'[НАВІГАЦІЯ] Ключове слово "{keyword}" → відділ: {info["name"]}')
                return {'id': dept_id, **info}

    return None


def get_all_departments(lang: str = 'uk') -> list:
    '''
    Повертає список усіх відділів магазину для відображення у довіднику.
    '''

    result = []
    for dept_id, dept_data in DEPARTMENTS.items():
        info = dept_data.get(lang, dept_data.get('uk'))
        result.append({'id': dept_id, **info})

    return result