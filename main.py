# main.py

from decimal import Decimal

from flask import Flask, render_template, request

from input_fields import Models, RealObject
from drop_scales import Scales
from button import Button
from drop_units import Units
from drop_country import Country


app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    scales = Scales()
    calc_button = Button()
    units = Units()
    country = Country()

    # Пустые переменные для шаблона.
    selected_country = "ru"
    selected_unit = "mm"
    selected_unit_2 = "mm"
    selected_scale_1 = "72"
    selected_scale_2 = "72"
    res_real = ""
    res_model_1 = ""
    res_model_2 = ""

    if request.method == "POST":
        # Забираем все строки из формы.
        active_field = request.form.get("active_field", "realSizeInput")
        selected_country = request.form.get("countrySize", "ru")   # Какую страну выбрали ("ru" или "us")
        selected_unit = request.form.get("units", "mm")            # Какие единицы выбрали ("mm", "cm", "m"...)
        selected_unit_2 = request.form.get("another-units", "mm")   # Единицы второй модели
        selected_scale_1 = request.form.get("scales", "72")             # Какой 1-й масштаб выбрали ("72", "48"...)
        selected_scale_2 = request.form.get("another-scale", "72")      # Какой 2-й масштаб выбрали ("72", "48"...)

        
        # Передаем готовые переменные в классы.
        real_object = RealObject(request.form.get("realSizeInput", ""))
        model_object = Models(request.form.get("modelSizeInput", ""))
        model_object_2 = Models(request.form.get("another-scale-input", ""))

        # Переводим выбранные масштабы в Decimal
        s1 = scales.get_scale_value(selected_scale_1)
        s2 = scales.get_scale_value(selected_scale_2)

        # Проверяем, подходит ли выбранная единица к новой стране
        available_units = units.get_units_list(selected_country)
        if selected_unit not in available_units:
            selected_unit = "in" if selected_country == "us" else "mm"
        if selected_unit_2 not in available_units:
            selected_unit_2 = "in" if selected_country == "us" else "mm"

        # Множители страны реального объекта и выбранных единиц моделей
        country_factor = Decimal("25.4") if selected_country == "us" else Decimal("1")
        unit_factor = units.convert_to(selected_country, selected_unit)
        unit_factor_2 = units.convert_to(selected_country, selected_unit_2)

        # Развилка расчётов.
        if active_field == "realSizeInput" and real_object.result > 0:
            real_mm = real_object.result * country_factor
            res_real = real_object.result
            res_model_1 = calc_button.model_size(real_mm / unit_factor, s1)
            res_model_2 = calc_button.model_size(real_mm / unit_factor_2, s2)

        elif active_field == "modelSizeInput" and model_object.result > 0:
            model_1_mm = model_object.result * unit_factor
            real_mm = calc_button.real_size(model_1_mm, s1)
            res_real = round(real_mm / country_factor, 2)
            res_model_1 = model_object.result
            res_model_2 = calc_button.model_size(real_mm / unit_factor_2, s2)

        elif active_field == "another-scale-input" and model_object_2.result > 0:
            model_2_mm = model_object_2.result * unit_factor_2
            real_mm = calc_button.real_size(model_2_mm, s2)
            res_real = round(real_mm / country_factor, 2)
            res_model_1 = calc_button.model_size(real_mm / unit_factor, s1)
            res_model_2 = model_object_2.result

    return render_template(
        "index.html",
        countries=country.data,
        active_field=active_field,
        scales=scales.scales,
        units=units.get_units_list(selected_country),
        selected_country=selected_country,
        selected_unit=selected_unit,
        selected_unit_2=selected_unit_2,
        selected_scale_1=selected_scale_1,
        selected_scale_2=selected_scale_2,
        res_real=res_real,
        res_model_1=res_model_1,
        res_model_2=res_model_2
    )

if __name__ == "__main__":
    app.run(debug=False)
