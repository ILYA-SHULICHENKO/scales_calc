# input_fields.py
import re
from decimal import Decimal

class MainInput:
    """Главный класс полей ввода"""

    def __init__(self, size_input):
        cleaned = re.sub(r'[^0-9.]', '', size_input)

        if cleaned:
            self.result = Decimal(cleaned)
        else:
            self.result = Decimal("0")
         

class RealObject(MainInput):
    """Реальный объект (масштаб 1:1)"""
    pass


class Models(MainInput):
    """Модель в определенном масштабе"""
    pass