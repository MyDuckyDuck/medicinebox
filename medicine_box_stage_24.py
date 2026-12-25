# === Stage 24: Топ записей ===
# Project: MedicineBox
from collections import Counter


def top_n_by_field(records, field, n):
    """
    Возвращает список из top-N «препаратов» по выбранному показателю.
    Показатель — это значение поля, а не название поля.
    Сортировка по убыванию количества вхождений.
    """
    if n < 1:
        raise ValueError("n должен быть положительным")

    counts = Counter()
    for record in records:
        counts[record.get(field)] += 1

    return [record for record, _ in counts.most_common(n)]


def top_n_by_sort_key(records, key_func, n):
    """
    Возвращает список из top-N «препаратов» по произвольной функции-ключу.
    Функция-ключ должна возвращать числовое значение для сравнения.
    Сортировка по убыванию значения ключа.
    """
    if n < 1:
        raise ValueError("n должен быть положительным")

    return sorted(records, key=key_func, reverse=True)[:n]


def top_n_by_days_left(records, expiry_field, n):
    """
    Возвращает список из top-N «препаратов» по дню, оставшемуся до срока годности.
    Днём, оставшимся до срока годности, считается разница между датой
    срока годности и текущей датой.
    """
    if n < 1:
        raise ValueError("n должен быть положительным")

    def days_left(record):
        expiry = record.get(expiry_field)
        if expiry is None:
            return -1
        delta = expiry - datetime.now()
        return delta.days

    return sorted(records, key=days_left, reverse=True)[:n]
