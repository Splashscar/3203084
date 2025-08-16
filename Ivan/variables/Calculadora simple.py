def calculadora():
    print("CALCULADORA SIMPLE")
    print("------------------")
try:
    num1 = float(input("Ingrese el primer numero: "))
    num2 = float(input("Ingrese el segundo numero: "))
    print("\nOperaciones disponibles:")
    print("1. suma")
    print("2. resta")
    print("3. multiplicacion")
    print("4. division")
    opcion = int(input("\nSeleccione una operacion (1-4):"))
    if opcion == 1:
        resultado = num1 + num2 
        operacion = "suma"
    elif opcion == 2:
        resultado = num1 - num2
        operacion = "resta"
    elif opcion == 3:
        resultado = num1 * num2
        operacion = "multiplicacion"
    elif opcion == 4:
        if num2 == 0:
          raise ZeroDivisionError("No se puede dividir por cero")
        resultado = num1 / num2
        operacion = "Division"
    else:
        raise ValueError("Opcion invalida")
    print(f"\nEl resultado de la {operacion} es: {resultado}")
except ValueError as e: 
    if "could not convert" in str(e):
        print("Error: Ingrese numero validos")
    else:
        print(f"Error: {e}")
calculadora()
         
