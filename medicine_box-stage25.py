# === Stage 25: Текстовая гистограмма ===
# Project: MedicineBox
def draw_quantity_histogram(medicines, label=""):
    """
    Рисует гистограмму распределения значений поля «количество»
    в текстовом виде из символов-блоков.

    medicines - список препаратов, каждый с полем «количество» (int).
    label - заголовок графика (опционально).
    """
    if not medicines:
        print("Нет препаратов для построения гистограммы.")
        return

    counts = {}
    for medicine in medicines:
        quantity = medicine.get("количество", 0)
        counts[quantity] = counts.get(quantity, 0) + 1

    max_count = max(counts.values())
    bar_char = "#"
    empty = " "

    print()
    if label:
        print(f"Распределение «количество» ({label})")
        print("=" * (len(label) + 2))

    sorted_quantities = sorted(counts.keys())
    width = 40
    for quantity in sorted_quantities:
        count = counts[quantity]
        bar = bar_char * count
        ratio = count / max_count if max_count else 0
        scaled = int(ratio * width)
        line = f"{quantity:>6} | {bar}{empty * (width - scaled)}  ({count})"
        print(line)

    print("-" * width)
    print(f"Максимум: {max_count} препаратов с данным количеством")
    print()
