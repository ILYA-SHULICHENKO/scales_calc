# drop_units.py
from decimal import Decimal

# Словарь единиц с коэффициентами перевода в миллиметры
UNITS_DATA = {
    "ru": {  # Если выбрана RU (мм)
        "mm": {"label": "мм", "factor": Decimal("1")},
        "cm": {"label": "см", "factor": Decimal("10")},
        "m":  {"label": "м",  "factor": Decimal("1000")},
    },
    "us": {  # Если выбрана US (дюймы)
        "in": {"label": "дюймы (in)", "factor": Decimal("25.4")},
        "ft": {"label": "футы (ft)",  "factor": Decimal("304.8")},
    }
}

class Units:
    """Выбор и перевод единиц измерения"""

    def __init__(self):
        self.units = UNITS_DATA

    def get_units_list(self, country_code):
        """Возвращает словарь единиц только для выбранной страны (для отрисовки в HTML)"""
        return self.units.get(country_code, self.units["ru"])

    def convert_to(self, country_code, unit_code):
        """Возвращает множитель для перевода в миллиметры"""
        return self.units[country_code][unit_code]["factor"]
