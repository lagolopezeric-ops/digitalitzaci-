inventari = {
    "poma": {"preu": 0.5, "estoc": 40},
    "pera": {"preu": 0.75, "estoc": 25},
    "kiwi": {"preu": 1.0, "estoc": 0}
}


def vendre(inventari, producte, quantitat):
    if producte in inventari:
        if inventari[producte]["estoc"] >= quantitat:
            inventari[producte]["estoc"] = inventari[producte]["estoc"] - quantitat
            return True

    return False


def valor_total(inventari):
    total = 0

    for producte in inventari:
        preu = inventari[producte]["preu"]
        estoc = inventari[producte]["estoc"]
        total = total + preu * estoc

    return total


def sense_estoc(inventari):
    productes = []

    for producte in inventari:
        if inventari[producte]["estoc"] == 0:
            productes = productes + [producte]

    return productes


print(vendre(inventari, "poma", 10))
print(vendre(inventari, "kiwi", 1))
print(vendre(inventari, "pinya", 1))
print(valor_total(inventari))
print(sense_estoc(inventari))