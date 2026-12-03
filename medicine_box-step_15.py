# === Stage 15: Статусы записей ===
# Project: MedicineBox
import datetime


LIFE_CYCLE_STATUSES = (
    "new",
    "in_use",
    "expired",
)


def is_valid_transition(from_status, to_status):
    return (from_status, to_status) in (
        ("new", "in_use"),
        ("new", "expired"),
        ("in_use", "expired"),
    )


def status_from_expiry(expiry_date):
    today = datetime.date.today()
    if expiry_date < today:
        return "expired"
    return "new"
