class Laskuri:
    def __init__(self, lkm):
        self.lkm = lkm
    def kasvata(self):
        self.lkm += 1

laskuri = Laskuri(0)

for i in range(5):
    laskuri.kasvata()
    print(f"Laskurin arvo: {laskuri.lkm}")