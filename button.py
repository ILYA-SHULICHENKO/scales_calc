# button.py

class Button:
    """Класс кнопки рассчета"""

    def __init__(self):
        pass

    def model_size(self, m_size, m_scale):
        """Расчет для модели"""
        return round(m_size / m_scale, 2)


    def real_size(self, r_size, r_scale):
        """Расчет для реального объекта"""
        return round(r_size * r_scale, 2)
 