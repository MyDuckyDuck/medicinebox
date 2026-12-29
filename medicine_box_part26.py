# === Stage 26: Календарная сетка ===
# Project: MedicineBox
from datetime import date, timedelta

DAY_WIDTH = 9
MONTH_NAMES = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
               "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
DOW = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]

def render_month_schedule(intake_date, intake_list, month, year):
    target_month = date(year, month, 1)
    target_weekday = target_month.weekday()
    offset = target_weekday - 6
    if offset < 0:
        offset += 7
    first_cell = target_month - timedelta(days=offset)
    lines = []
    lines.append(f"Приём в {intake_date.strftime('%d.%m')} — {intake_list}.")
    lines.append(f"Календарь на {MONTH_NAMES[month - 1]} {year}:")
    for week in range(6):
        line = "   | " + " ".join(DOW) + "   |"
        lines.append(line)
        for day_offset in range(7 * week, 7 * week + 7):
            cell_date = first_cell + timedelta(days=day_offset)
            cell = ""
            if cell_date.month == month:
                cell += str(cell_date.day)
            cell += " " * (DAY_WIDTH - len(cell))
            lines.append("   | " + cell + "|")
    return lines

def mark_intake_lines(lines, intake_date, intake_list):
    target = date(intake_date.year, intake_date.month, intake_date.day)
    first_cell = date(intake_date.year, intake_date.month, 1)
    offset = (first_cell.weekday() - 6) % 7
    day_offset = (target - first_cell).days - offset
    for idx, line in enumerate(lines):
        if line.strip() == str(target.day):
            lines[idx] = "   | " + " " * 9 + f"[{intake_list}]" + "|".join(
                [" " * 9] * 6)
    return lines

def print_month_schedule(intake_date, intake_list, month, year):
    lines = render_month_schedule(intake_date, intake_list, month, year)
    lines = mark_intake_lines(lines, intake_date, intake_list)
    print("\n".join(lines))
