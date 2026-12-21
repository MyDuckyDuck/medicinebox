# === Stage 22: Серии по дням ===
# Project: MedicineBox
from datetime import date


def group_consecutive_days(dates):
    """Группирует список дат в блоки подряд идущих дней.

    Вход: итерируемый объект с датами (datetime.date), возможно в
    произвольном порядке, с повторениями.
    Выход: список кортежей, где каждый кортеж — список дат одной группы.
    Группы возвращаются в порядке возрастания начальной даты.
    """
    unique = sorted(set(dates))
    groups = []
    current = [unique[0]] if unique else []
    for item in unique[1:]:
        if item == current[-1] + __import__("datetime").timedelta(days=1):
            current.append(item)
        else:
            groups.append(current)
            current = [item]
    if current:
        groups.append(current)
    return groups
