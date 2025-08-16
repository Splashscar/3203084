lista = ["Suma", "Restar", "Multiplicar", "Division"]
a = int(input("Ingrese un numero: "))
b = int(input("Ingrese otro numero: "))
ingresar = (int(input("Ingrese el valor de referncia: 1.Suma," \
" 2. Resta," \
" 3. Multiplicacion,"
" 4. division: ")))
if ingresar == 1:
    print(lista[0])
    print(a + b)
elif ingresar == 2:
    print(lista[1])
    print(a - b)
elif ingresar == 3:
    print(lista[2])
    print(a * b)    
elif ingresar == 4:
    print(lista[3])
    print(a / b) 

