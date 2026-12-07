class Pankkitili:
    def __init__(self, omistaja, saldo=0):
        self.omistaja = omistaja
        self.saldo = saldo

    def talletus(self, maara):
        if maara < 0:
            return "Virheellinen lukema"
        self.saldo += maara
        
    def otto(self, maara):
        if self.saldo < maara:
            return "Tilillä ei ole tarpeeksi katetta."
        self.saldo -= maara
       
    def kate(self):
        return f"{self.omistaja}: {self.saldo} euroa"

tili = Pankkitili("Marjukka")
tili2 = Pankkitili("Heli", 500)

tili.talletus(500)
print(tili.kate())

print(tili.talletus(-10))

tili.otto(100)
print(tili.kate())

print(tili.otto(800))
print(tili.kate())

print(tili2.kate())