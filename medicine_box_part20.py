# === Stage 20: Месячный отчёт ===
# Project: MedicineBox
from datetime import datetime


def parse_date(text):
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError("Неверный формат даты: %s" % text)


def current_month():
    return parse_date(datetime.now().strftime("%Y-%m-%d")).strftime("%Y-%m")


def build_month_key(month, year):
    month = month % 12
    if month == 0:
        month = 12
    return "%04d-%02d" % (year, month)


def aggregate_by_month(records):
    totals = {}
    for record in records:
        date = parse_date(record["date"])
        key = build_month_key(date.month, date.year)
        entry = totals.setdefault(key, {"count": 0, "total": 0.0})
        entry["count"] += 1
        entry["total"] += record.get("amount", 0.0)
    return totals


def format_report(month, previous_month, totals, previous):
    label = month + " " + str(totals.get(month, {"count": 0, "total": 0.0}))
    prev_label = previous_month + " " + str(previous.get(previous_month, {"count": 0, "total": 0.0}))
    line = "=" * 40 + "\nМесячный отчёт\n"
    line += label + "\n"
    line += prev_label + "\n"
    line += "-" * 40 + "\n"
    line += "Принятых препаратов: %d\n" % totals.get(month, {"count": 0})["count"]
    line += "Суммарно: %.2f\n" % totals.get(month, {"total": 0.0})["total"]
    if month in previous:
        line += "Прошлый месяц: %d препаратов, %.2f суммарно\n" % (
            previous[month]["count"], previous[month]["total"])
        diff = totals[month]["total"] - previous[month]["total"]
        direction = "больше" if diff > 0 else "меньше" if diff < 0 else "без изменений"
        line += "Изменение суммарно: %.2f (%s)\n" % (diff, direction)
    else:
        line += "В прошлом месяце данных нет\n"
    return line


def monthly_report(records, month="now", previous="last"):
    totals = aggregate_by_month(records)
    previous_totals = aggregate_by_month(records)
    if previous == "last":
        date = parse_date(datetime.now().strftime("%Y-%m-%d"))
        previous_month = build_month_key(date.month - 1, date.year)
    else:
        previous_month = previous
    return format_report(current_month(), previous_month, totals, previous_totals)
