# === Stage 27: Взвешенный рейтинг ===
# Project: MedicineBox
import math


def _clamp(value, low, high):
    return max(low, min(high, value))


def _safe_divide(numerator, denominator):
    if denominator == 0:
        return 0.0
    return numerator / denominator


class Medication:
    def __init__(self, name, form, quantity, expiry_date):
        self.name = name
        self.form = form
        self.quantity = quantity
        self.expiry_date = expiry_date


def freshness_score(expiry_date, reference_date):
    delta_days = (reference_date - expiry_date).days
    return _clamp(delta_days, 0, 365)


def dosage_score(quantity):
    return _clamp(quantity, 0, 10)


def availability_score(form):
    score_map = {
        "tablets": 0.9,
        "capsules": 0.85,
        "syrup": 0.8,
        "injection": 0.7,
        "ointment": 0.75,
        "drops": 0.6,
    }
    return score_map.get(form.lower(), 0.5)


def weighted_rating(medication, reference_date, weights):
    freshness_weight = weights.get("freshness", 0.4)
    dosage_weight = weights.get("dosage", 0.35)
    availability_weight = weights.get("availability", 0.25)

    freshness_component = freshness_score(medication.expiry_date, reference_date)
    dosage_component = dosage_score(medication.quantity)
    availability_component = availability_score(medication.form)

    weighted_sum = (
        freshness_component * freshness_weight
        + dosage_component * dosage_weight
        + availability_component * availability_weight
    )

    total_weight = (
        freshness_weight + dosage_weight + availability_weight
    )
    if total_weight == 0:
        return 0.0
    normalized_score = weighted_sum / total_weight
    return round(normalized_score, 2)


def rank_medications(medications, reference_date, weights):
    scored = [
        {
            "name": medication.name,
            "form": medication.form,
            "quantity": medication.quantity,
            "expiry_date": medication.expiry_date,
            "rating": weighted_rating(medication, reference_date, weights),
        }
        for medication in medications
    ]
    scored.sort(key=lambda item: item["rating"], reverse=True)
    return scored
