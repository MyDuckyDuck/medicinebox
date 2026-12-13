# === Stage 19: Общая сводка ===
# Project: MedicineBox
from collections import Counter


def summarize_medicines(medicines):
    if not medicines:
        return {
            "total": 0,
            "by_form": {},
            "fresh": [],
        }

    by_form = Counter()
    for medicine in medicines:
        by_form[medicine["form"]] += medicine["quantity"]

    fresh = sorted(
        medicines,
        key=lambda m: m.get("last_taken", ""),
        reverse=True,
    )

    return {
        "total": len(medicines),
        "by_form": dict(by_form),
        "fresh": fresh[:5],
    }


def format_summary(summary):
    lines = [
        f"Всего препаратов: {summary['total']}",
    ]

    if summary["by_form"]:
        lines.append("По формам:")
        for form, quantity in sorted(
            summary["by_form"].items(), key=lambda kv: kv[1], reverse=True
        ):
            lines.append(f"  {form}: {quantity}")
    else:
        lines.append("По формам: (нет данных)")

    lines.append("Самые свежие записи:")
    if summary["fresh"]:
        for record in summary["fresh"]:
            lines.append(f"  {record['name']} - {record['taken_at']}")
    else:
        lines.append("  (нет данных)")

    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {
            "name": "Парацетамол",
            "form": "таблетки",
            "quantity": 20,
            "last_taken": "2023-01-15",
        },
        {
            "name": "Аспирин",
            "form": "таблетки",
            "quantity": 10,
            "last_taken": "2023-01-20",
        },
        {
            "name": "Ментол",
            "form": "капли",
            "quantity": 5,
            "last_taken": "2023-01-10",
        },
    ]

    result = summarize_medicines(sample)
    print(format_summary(result))
