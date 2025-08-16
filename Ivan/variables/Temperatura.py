def convertir_temperatura():
    print("CONVERSOR DE TEMPERATURA")
    print("2. Celsius a Kelvin")
    print("3. Farenheit a Celsius")
    print("4. Farenhei a Kelvin")
    print("5. Kelvin a Celsius")
    print("6. Kelvin a Farenheit")
try: 
    opcion = int(input("Seleccione una opcion (1,6): "))    
    if opcion < 1 or opcion > 6:
        print("Opcion invalida")
        
    
    temp = float(input("Ingrese la temperatura: "))
    if opcion == 1:
        resultado = (temp * 9/5) + 32
        print(f"{temp} C = {resultado} F")
    elif opcion == 2:
        resultado = temp + 273.15
        print(f"{temp} C = {resultado} K")
    elif opcion == 3:
        resultado = (temp - 32) * 5/9
        print(f"{temp} F = {resultado} C")
    elif opcion == 4:
        resultado = ((temp - 32)* 5/9) + 273.15
        print(f"{temp} f = {resultado} K")
    elif opcion == 5:
        resultado = temp - 273.15
        print(f"{temp} K = {resultado} C")
    elif opcion == 6:
        resultado = (temp - 273.15) * 9/5 + 32
        print(f"{temp} K = {resultado} F")

except ValueError:
    print("Error, Debes ingresar un numero entero del 1 al 6.")
    