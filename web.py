from flask import Flask, render_template, request
from prevodnik import na_fahrenheit, na_kelvin
from prvocisla import najdi_prvocisla

app = Flask(__name__)

NEJVYSSI_CISLO = 100000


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


@app.route("/prvocisla")
def prvocisla():
    konec = request.args.get("konec", 100, type=int)
    if konec > NEJVYSSI_CISLO:
        konec = NEJVYSSI_CISLO

    nalezena = najdi_prvocisla(konec)
    return render_template(
        "prvocisla.html",
        konec=konec,
        nejvyssi=NEJVYSSI_CISLO,
        nalezena=nalezena,
    )
