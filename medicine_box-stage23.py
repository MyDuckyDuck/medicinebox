# === Stage 23: Сроки годности ===
# Project: MedicineBox
import datetime


def parse_date(text):
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y", "%Y%m%d"):
        try:
            return datetime.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError("Неверный формат даты: %r" % text)


def parse_quantity(text):
    value = float(text)
    if value != int(value):
        raise ValueError("Количество должно быть целым: %r" % text)
    return int(value)


class Medicine:
    def __init__(self, name, form, quantity, expiry):
        self.name = name
        self.form = form
        self.quantity = quantity
        self.expiry = expiry


def load_medicines(path):
    medicines = []
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            name, form, quantity, expiry = line.split(",")
            medicines.append(
                Medicine(
                    name=name.strip(),
                    form=form.strip(),
                    quantity=parse_quantity(quantity),
                    expiry=parse_date(expiry),
                )
            )
    return medicines


def find_expiring_soon(medicines, days=30):
    today = datetime.date.today()
    limit = today + datetime.timedelta(days=days)
    expiring = []
    for medicine in medicines:
        remaining = medicine.expiry - today
        if 0 <= remaining <= datetime.timedelta(days=days):
            expiring.append((medicine, remaining))
    expiring.sort(key=lambda item: item[1])
    return expiring


def format_report(medicines):
    expiring = find_expiring_soon(medicines)
    if not expiring:
        return "Истекающих препаратов не обнаружено."
    lines = ["Истекающие препараты (в течение %d дней):" % datetime.timedelta(days=30)]
    for medicine, remaining in expiring:
        days_left = (medicine.expiry - datetime.date.today()).days
        lines.append(
            "  - %s (%s): %d шт., срок годности %s (%d дней)"
            % (
                medicine.name,
                medicine.form,
                medicine.quantity,
                medicine.expiry.isoformat(),
                days_left,
            )
        )
    return "\n".join(lines)


if __name__ == "__main__":
    for report in (format_report, ):
        print(report())
