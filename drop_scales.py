# drop_scales.py

import json

from decimal import Decimal

with open("sizes.json", "r", encoding="utf-8") as f:
    SCALES_DATA = json.load(f)


class ScaleDown:
    """Класс выбора масштаба"""

    def __init__(self):
        self.scales = SCALES_DATA

    def get_scale_value(self, selected_value):
        """Проверяет выбранный пользователем масштаб"""
        return Decimal(str(selected_value))

class Scales(ScaleDown):
    pass

