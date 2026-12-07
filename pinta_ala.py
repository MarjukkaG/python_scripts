
def laskePintaAla(pituus, leveys, yksikko):
    pinta_ala_m2 = pituus * leveys

    match yksikko:
        case "m2":
            return f"Tontin pinta-ala on {pinta_ala_m2} neliömetriä"
        case "aari":
            return f"Tontin pinta-ala on {pinta_ala_m2 / 100} aaria"
        case "ha":
            return f"Tontin pinta-ala on {pinta_ala_m2 / 10000} hehtaaria"
        case _:
            return "Virheellinen mittayksikkö"
    
print(laskePintaAla(30, 100, "m2"))  
print(laskePintaAla(30, 100, "aari"))
print(laskePintaAla(30, 100, "ha"))
print(laskePintaAla(30, 100, "km2"))


