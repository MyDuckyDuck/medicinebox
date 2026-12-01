# === Stage 14: Избранное ===
# Project: MedicineBox
import datetime


class Favorite:
    """Пометка избранности для препарата."""

    def __init__(self, drug_name, marked_on=None):
        self.drug_name = drug_name
        self.marked_on = marked_on or datetime.date.today()

    def __repr__(self):
        return f"Favorite(drug_name={self.drug_name!r}, marked_on={self.marked_on!r})"


class FavoriteBook:
    """Список избранных препаратов с пометками и управлением."""

    def __init__(self):
        self._favorites = []

    def __len__(self):
        return len(self._favorites)

    def __contains__(self, drug_name):
        return any(fav.drug_name == drug_name for fav in self._favorites)

    def __iter__(self):
        return iter(list(self._favorites))

    def add_favorite(self, drug_name):
        """Добавить препарат в избранное.

        Добавляет пометку, если препарата ещё нет в списке.
        Если препарат уже избран, пометку не дублирует.
        """
        if self.contains(drug_name):
            return
        self._favorites.append(Favorite(drug_name))

    def remove_favorite(self, drug_name):
        """Снять пометку избранного препарата.

        Возвращает True, если пометка была снята, и False,
        если препарата в избранном не было.
        """
        for index, fav in enumerate(self._favorites):
            if fav.drug_name == drug_name:
                del self._favorites[index]
                return True
        return False

    def contains(self, drug_name):
        """Проверить, есть ли препарат в избранном."""
        return drug_name in self._favorites

    def get_favorite(self, drug_name):
        """Вернуть пометку для препарата или None."""
        for fav in self._favorites:
            if fav.drug_name == drug_name:
                return fav
        return None

    def get_favorites(self):
        """Вернуть список избранных препаратов."""
        return list(self._favorites)

    def is_empty(self):
        """Проверить, пуст ли список избранных."""
        return not self._favorites

    def clear(self):
        """Очистить весь список избранных препаратов."""
        self._favorites.clear()
