
def tarkastaPostinumero(postinumero):
    
    if len(postinumero) == 5 and postinumero.isdigit():
        return True
    
    return False

print(tarkastaPostinumero("50100"))
print(tarkastaPostinumero("00100"))
print(tarkastaPostinumero("123456"))
print(tarkastaPostinumero("K54-92"))
print(tarkastaPostinumero("8454"))
print(tarkastaPostinumero("1.223"))


