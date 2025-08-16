edad = int(input("Ingrese la edad del estudiante: "))
if edad < 12:
    print("Niño")
elif 12 <= edad <= 17:
    print("Adolecente")
else:
    print("Adulto")