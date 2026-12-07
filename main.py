# main.py

from decimal import Decimal

from flask import Flask, render_template, request

from input_fields import MainInput
from drop_scales import ScaleDown
from button import Button
from drop_units import Units
from drop_country import Country

