from flask import Flask, request
from prevodnik import na_fahrenheit, na_kelvin

app = Flask(__name__)


@app.route("/")
def uvod():
    celsius = float(request.args.get("celsius", 20))
    fahrenheit = na_fahrenheit(celsius)
    kelvin = na_kelvin(celsius)

    return f"""
    <h1>Převodník teploty</h1>
    <form>
        <input name="celsius" value="{celsius}">
        <button>Převést</button>
    </form>
    <p>{celsius} °C je {fahrenheit} °F a {kelvin} K</p>
    """
