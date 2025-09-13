import random
total = 0
while True:
    cartas = random.randint(1,13)
    print(f"te ha tocado {cartas}")
    total += cartas
    if total >= 21:
        print(total)
        print("has perdio")
        exit()
    elif total == 21:
        print(total)
        print("has ganado")
        exit()
    seguir = input("te plantas o sigues?: ").lower()
    print(f"ahora en total tienes: {total}")
    if seguir == "sigo":
        print("siguiente")
    else:
        cartas_restantes = 21-total
        print(f"te he fan faltado: {cartas_restantes} )")
        exit()
    
