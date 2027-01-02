# === Stage 28: Активность по дням недели ===
# Project: MedicineBox
from collections import Counter

DAY_ORDER = [
    "Понедельник",
    "Вторник",
    "Среда",
    "Четверг",
    "Пятница",
    "Суббота",
    "Воскресенье",
]


def build_activity_map(schedule):
    activity = Counter()
    for day, value in schedule.items():
        if day in DAY_ORDER:
            activity[DAY_ORDER.index(day)] += value
    return activity


def format_activity_map(activity):
    lines = []
    for index, day in enumerate(DAY_ORDER):
        lines.append(f"{day:<12}: {activity[index]}")
    return "\n".join(lines)


def print_activity_map(schedule):
    activity = build_activity_map(schedule)
    print(format_activity_map(activity))
