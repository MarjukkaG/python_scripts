import math

mittaukset = [12.3, -4.7, 8.1, -2.9, 15.6, 0.4, -8.3, 6.5]

suurin = max(mittaukset)
pienin = min(mittaukset)
print(f"Suurin arvo: {round(suurin, 2)}") 
print(f"Pienin arvo: {round(pienin, 2)}")

lkm = len(mittaukset)
print(f"Mittausten lukumäärä: {round(lkm, 2)}")

keskiarvo = sum(mittaukset) / lkm
print(f"Mittausten keskiarvo: {round(keskiarvo, 2)}")
      
vaihteluvali = abs(suurin - pienin)
print(f"Vaihteluväli: {round(vaihteluvali, 2)}")

for mittaus in mittaukset:
        print(f"Mittauksen neliöjuuri: {round(math.sqrt(abs(mittaus)), 2)}")

        print(f"Mittauksen neliö: {round(mittaus ** 2, 2)}")