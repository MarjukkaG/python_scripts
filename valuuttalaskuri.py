
class Valuutta:
    def __init__(self, valuuttakurssit):
        self.valuuttakurssit = valuuttakurssit

    def haeKurssi(self, valuuttakoodi):
        return self.valuuttakurssit[valuuttakoodi]
    
    def muunna(self, euromaara, kohdevaluutta):
        kurssi = self.haeKurssi(kohdevaluutta)
        return euromaara * kurssi

 valuuttakurssit = {
        "USD": 1.17,
        "GBP": 0.87,
        "SEK": 10.92,
        "NOK": 10.74,
        "JPY": 184.87
    }

valuuttalaskuri = Valuutta(valuuttakurssit)

kruunuR = valuuttalaskuri.haeKurssi("SEK")
print(f"Ruotsin kruunun kurssi: {kruunuR}")

punta = valuuttalaskuri.haeKurssi("GBP")
print(f"Englannin punnan kurssi: {punta}")

dollari = valuuttalaskuri.muunna(50, "USD")
print(f"50 euroa on n. {dollari:.2f} Yhdysvaltain dollaria.")

jeni = valuuttalaskuri.muunna(50, "JPY")
print(f"50 euroa on n. {jeni:.2f} Japanin jeniä.")

kruunuN = valuuttalaskuri.muunna(50, "NOK")
print(f"50 euroa on n. {kruunuN:.2f} Norjan kruunua.")

kruunuR = valuuttalaskuri.muunna(50, "SEK")
print(f"50 euroa on n. {kruunuR:.2f} Ruotsin kruunua.")


