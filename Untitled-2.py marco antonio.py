n = int (input("¿cuantos datos deseas ingresar?"))
datos = []
contador = 0
while contador < n:
    valor = float(input(f"ingrese el valor {contador + 1}:"))
    datos.append(valor)
    contador += 1

indice = 0
suma = 0
maximo = datos[0]
minimo = datos[0]
positivos = 0
negativos = 0
ceros = 0

while indice < n:
    valor = datos[indice]
    suma += valor

    if valor> maximo:
        maximo = valor
    if valor < minimo:
        minimo = valor

    if valor > 0:
        positivos += 1
    elif valor < 0:
        negativos += 1
    else: 
     ceros += 1

    indice += 1

promedio = suma / n

print("\nresultados del anàlisis:")
print("datos ingresados :",datos)
print("suma:",promedio)
print("valor maximo:",maximo)
print("valor minimo:",minimo)
print("cantidad de positivos:",positivos)
print("cantidad de negativos:",negativos) 
print("cantidad de ceros:",ceros)