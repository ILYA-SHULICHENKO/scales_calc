# drop_country.py

COUNTRY = {
    "ru": {"value": "ru", "label": "RU (мм)"},
    "us": {"value": "us", "label": "US (дюймы)"},
}

class Country:
    """Класс смены страны"""

    def __init__(self):
        self.data = COUNTRY

    def change_country(self, country):
        """Добавляет имена стран в HTML"""
        return self.data.get(country, self.data['ru'])
