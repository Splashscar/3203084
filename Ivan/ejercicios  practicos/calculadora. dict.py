def suma(nums):
    return sum(nums)
def resta (nums):
    resultado = nums[0]
    for n in nums[1:]:
        resultado -= n
    return resultado 
def multiplicacion (nums):
    resultado = 1
    for n in nums:
        resultado *= n
    return resultado
def division (nums):
    resultado = nums[0]
    for n in nums[1:]:
        if n != 0:
            resultado /= n
        else:
            print("Error: Division por cero")
            return None 
    return resultado
operaciones = {
    1: ("Suma", suma),
    2: ("Resta", resta),
    3: ("Multiplicacion", multiplicacion),
    4: ("Division", division)
} 
numeros = []

cantidad = int(input("¿Cuántos números quieres ingresar? "))
for i in range(cantidad):
    num = float(input("Ingrese el numero {i + 1}:"))
    numeros.append(num)
print("\n Seleccione una operacion: ")
for clave, (nombre,_) in operaciones.items():
    print(f"{clave}: {nombre}")

op = int(input("Opcion: "))
if op in operaciones:
    nombre, funcion = operaciones[op] 
    resultado = funcion(numeros)
    if resultado is not None:
        print(f"El resultado de la {nombre} es: {resultado}")
    else:
        print("Opcion no valida")  