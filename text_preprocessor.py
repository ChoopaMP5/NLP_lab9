'''
Модуль попередньої обробки тексту запиту користувача.
Виконує токенізацію, видалення стоп-слів та лематизацію.
'''

import warnings
warnings.filterwarnings('ignore')


try:
    import spacy
    nlp = spacy.load('uk_core_news_sm')
    SPACY_AVAILABLE = True
except (OSError, ImportError):
    nlp = None
    SPACY_AVAILABLE = False


def preprocess_text(text: str) -> str:
    '''
    Попередня обробка тексту запиту користувача.

    Послідовність операцій:
        1. Токенізація - розбиття тексту на окремі лексичні одиниці (токени).
        2. Видалення стоп-слів - фільтрація службових слів.
        3. Видалення небуквених символів - залишаємо лише літерні токени.
        4. Лематизація - зведення кожного токена до базової словникової форми.
    '''

    if not SPACY_AVAILABLE or not nlp:
        result = text.lower().strip()
        return result

    # Передача тексту до моделі spaCy для аналізу
    doc = nlp(text)

    # Фільтрація токенів: без стоп-слів, лише літерні слова, лематизація
    filtered_tokens = [
        token.lemma_.lower()
        for token in doc
        if not token.is_stop and token.text.isalpha()
    ]

    preprocessed = ' '.join(filtered_tokens)

    print(f'[ПРЕПРОЦЕСИНГ] Оригінал   : "{text}"')
    print(f'[ПРЕПРОЦЕСИНГ] Оброблений : "{preprocessed}"')

    return preprocessed if preprocessed.strip() else text.lower().strip()