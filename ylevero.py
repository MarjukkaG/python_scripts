vuositulot = int(input("Anna vuositulosi: "))
asuu_Ahvenanmaalla = input("Asutko Ahvenanmaalla? ")
ylevero = 0.025 * (vuositulot - 15150)
mediamaksu = 128

if vuositulot >= 14000 and asuu_Ahvenanmaalla == "Kyllä":
    print(f"Ahvenanmaan mediamaksu {vuositulot} euron vuosituloilla {mediamaksu} euroa")
    
elif vuositulot > 15150:
        print(f"Yleisradiovero on {vuositulot} euron vuosituloilla {ylevero} euroa")
else:
    print("Alle 14000 euron vuositulosta ei tarvitse maksaa yleisradioveroa tai Ahvenanmaan mediamaksua")