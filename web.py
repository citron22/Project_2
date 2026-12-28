from flask import Flask
from prevodnik import na_fahrenheit

app = Flask(__name__)


@app.route("/")
def uvod():
    vysledek = na_fahrenheit(20)
    return f"20 °C je {vysledek} °F"

