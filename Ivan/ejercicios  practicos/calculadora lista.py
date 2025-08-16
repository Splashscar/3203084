
numeros = []

cantidad = int(input("¿Cuántos números quieres ingresar? "))

for i in range(cantidad):
    num = float(input(f"Ingrese el número {i+1}: "))
    numeros.append(num)

print("\nSeleccione una operación:")
print("1: Suma")
print("2: Resta")
print("3: Multiplicación")
print("4: División")

ope = int(input("Opción: "))

if ope == 1:
    resultado = sum(numeros)
elif ope == 2:
    resultado = numeros[0]
    for n in numeros[1:]:
        resultado -= n
elif ope == 3:
    resultado = 1
    for n in numeros:
        resultado *= n
elif ope == 4:
    resultado = numeros[0]
    for n in numeros[1:]:
        if n != 0:
            resultado /= n
        else:
            print("Error: división por cero")
            resultado = None
            break
else:
    print("Opción no válida")
    resultado = None

if resultado is not None:
    print(f"\nEl resultado es: {resultado}")