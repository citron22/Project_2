


def na_fahrenheit(celsius):
    fahrenheit = celsius * 9 / 5 + 32
    return fahrenheit

def na_kelvin(celsius):
    return celsius + 273.15


stupne = float(input("Zadej stupně Celsia: "))
vysledek = na_fahrenheit(stupne)
print("Ve Fahrenheitech:", vysledek)
vysledek = na_kelvin(stupne)
print(f"V kelvinech: {vysledek} K")