# === Stage 13: Массовое обновление ===
# Project: MedicineBox
import datetime


class MedicineBoxError(Exception):
    pass


class ConditionFilter:
    def __init__(self, predicate):
        self.predicate = predicate

    def __call__(self, medicine):
        return self.predicate(medicine)


def parse_condition(text):
    text = text.strip().lower()

    if text in ("все", "все препараты", "everything"):
        return ConditionFilter(lambda medicine: True)

    if text in ("без", "исключить", "не"):
        raise MedicineBoxError("Некорректное условие: используйте 'есть' или конкретные поля")

    has_field = False

    for field_name in ("название", "форма"):
        if field_name in text:
            has_field = True

    if not has_field:
        raise MedicineBoxError("Условие должно содержать поле: название или форма")

    field_name = None
    field_value = None

    if "название" in text:
        field_name = "название"
        field_value = text.split("название", 1)[1].strip()
    elif "форма" in text:
        field_name = "форма"
        field_value = text.split("форма", 1)[1].strip()

    if field_value is None:
        raise MedicineBoxError("Укажите значение для выбранного поля")

    return ConditionFilter(lambda medicine, name=field_name, value=field_value: getattr(medicine, name, "").lower() == value.lower())


def build_preview(current_medicines, condition):
    matched = [medicine for medicine in current_medicines if condition(medicine)]

    changes = []

    for medicine in matched:
        changes.append({
            "название": medicine.name,
            "форма": medicine.form,
            "количество": medicine.quantity,
            "срок годности": medicine.expiry,
        })

    return {
        "найдено препаратов": len(matched),
        "изменения": changes,
    }


def preview_update(current_medicines, condition, changes):
    preview = build_preview(current_medicines, condition)

    for change in changes:
        for medicine in matched_medicines:
            if medicine.name == change["название"] and medicine.form == change["форма"]:
                medicine.quantity = change["количество"]
                medicine.expiry = change["срок годности"]
                break

    return preview


class Medicine:
    def __init__(self, name, form, quantity, expiry):
        self.name = name
        self.form = form
        self.quantity = quantity
        self.expiry = expiry


def update_medicines(medicines, condition, changes):
    preview = build_preview(medicines, condition)

    if not preview["найдено препаратов"]:
        raise MedicineBoxError("Ничего не найдено по условию")

    for change in changes:
        for medicine in medicines:
            if medicine.name == change["название"] and medicine.form == change["форма"]:
                medicine.quantity = change["количество"]
                medicine.expiry = change["срок годности"]
                break

    return preview


if __name__ == "__main__":
    sample = [
        Medicine("Аспирин", "таблетки", 10, datetime.date(2025, 1, 1)),
        Medicine("Ибупрофен", "капсулы", 5, datetime.date(2024, 6, 1)),
    ]

    condition = parse_condition("форма капсулы")
    changes = [{"название": "Ибупрофен", "форма": "капсулы", "количество": 20, "срок годности": datetime.date(2026, 1, 1)}]

    preview = update_medicines(sample, condition, changes)

    print("Найдено препаратов:", preview["найдено препаратов"])
    for change in preview["изменения"]:
        print(change)
