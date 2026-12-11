# === Stage 18: Просмотр истории ===
# Project: MedicineBox
from datetime import date


def format_expiration(expiry: date) -> str:
    if expiry is None:
        return "без срока годности"
    remaining = (expiry - date.today()).days
    if remaining < 0:
        return "просрочен"
    if remaining == 0:
        return "исправен до сегодня"
    if remaining < 30:
        return f"исправен ещё {remaining} дн."
    if remaining < 365:
        return f"исправен ещё {remaining // 30} мес."
    return f"исправен ещё {remaining // 365} г."


def compact_record(record: dict) -> str:
    name = record.get("name", "без названия")
    form = record.get("form", "—")
    quantity = record.get("quantity", 0)
    expiry = record.get("expiry", None)
    line = f"• {name} ({form})"
    if quantity is not None:
        line += f", кол-во: {quantity}"
    if expiry is not None:
        line += f", срок: {format_expiration(expiry)}"
    return line


def render_history(records: list) -> str:
    if not records:
        return "История пуста."
    out = "История препаратов:\n"
    for index, record in enumerate(records, start=1):
        out += f"{index}. {compact_record(record)}\n"
    return out.rstrip() + "\n"


if __name__ == "__main__":
    sample = [
        {"name": "Аспирин", "form": "таб. 500 мг", "quantity": 10, "expiry": date(2025, 12, 1)},
        {"name": "Перекись водорода", "form": "раствор 3%", "quantity": 1, "expiry": date(2020, 1, 1)},
        {"name": "Активированный уголь", "form": "таб.", "quantity": 20},
    ]
    print(render_history(sample))
