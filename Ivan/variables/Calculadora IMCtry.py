peso = float(input("Ingrese el peso en kg: "))
altura = float(input("Ingrese la altura en metros: "))
imc = (peso / (altura ** 2))
if imc < 18.5: 
    categoria = "Bajo peso"
elif imc < 25:
    categoria = "Peso normal"
elif imc < 30:
    categoria = "Sobrepeso"
else:
    categoria = "Obesidad"
print (f"Su imc es: {imc:.2f}")
print (f"Categoria: {categoria}")    

