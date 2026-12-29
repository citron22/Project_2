from flask import Flask
from prevodnik import na_fahrenheit, na_kelvin

app = Flask(__name__)


@app.route("/")
def uvod():
    vysledek1 = na_fahrenheit(20)
    vysledek2 = na_kelvin(20)

    return f"20 °C je {vysledek1} °F a {vysledek2} K"


