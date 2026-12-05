# === Stage 16: Смена статуса ===
# Project: MedicineBox
from datetime import date, datetime


VALID_TRANSITIONS = {
    "new": {"expired", "consumed", "discarded"},
    "expired": {"discarded", "consumed"},
    "consumed": set(),
    "discarded": set(),
}


def check_transition(current_status, target_status):
    allowed = VALID_TRANSITIONS.get(current_status, set())
    if target_status not in allowed:
        raise ValueError(
            f"Недопустимый переход из статуса «{current_status}» в «{target_status}»"
        )
    return True


def build_reason(current_status, target_status, reason):
    return f"Статус: {current_status} -> {target_status}. Причина: {reason}"


class Medicine:

    def __init__(self, name, form, quantity, expiration_date):
        self.name = name
        self.form = form
        self.quantity = quantity
        self.expiration_date = expiration_date
        self.status = "new"

    def set_status(self, target_status, reason):
        check_transition(self.status, target_status)
        self.status = target_status
        self.last_reason = build_reason(self.status, target_status, reason)
        return self.status

    def is_expired(self, today=None):
        today = today or date.today()
        return today > self.expiration_date

    def __str__(self):
        return (
            f"{self.name} [{self.form}], "
            f"количество: {self.quantity}, "
            f"срок годности: {self.expiration_date}, "
            f"статус: {self.status}"
        )


def demo():
    medicine = Medicine("Парацетамол", "таблетки", 20, date(2025, 12, 31))
    print(medicine)

    print(medicine.set_status("consumed", "Принял 2 таблетки"))
    print(medicine)

    try:
        medicine.set_status("discarded", "Попытка после уже принятого")
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    demo()
