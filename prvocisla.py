def je_prvocislo(cislo):
    if cislo < 2:
        return False
    delitel = 2
    while delitel * delitel <= cislo:
        if cislo % delitel == 0:
            return False
        delitel = delitel + 1
    return True


def najdi_prvocisla(konec):
    nalezena = []
    for cislo in range(0, konec + 1):
        if je_prvocislo(cislo):
            nalezena.append(cislo)
    return nalezena
