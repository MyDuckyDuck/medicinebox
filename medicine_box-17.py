# === Stage 17: История изменений ===
# Project: MedicineBox
import datetime


class MedicationHistory:
    def __init__(self):
        self.changes = []

    def record_change(self, medication, field, old_value, new_value):
        change = {
            'medication': medication,
            'field': field,
            'old_value': old_value,
            'new_value': new_value,
            'timestamp': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        }
        self.changes.append(change)

    def get_history(self, medication):
        history = [
            change for change in self.changes
            if change['medication'] == medication
        ]
        return history

    def log(self, medication, field, old_value, new_value):
        print(f'{medication}: {field} изменён с {old_value} на {new_value} ({datetime.datetime.now()})')
