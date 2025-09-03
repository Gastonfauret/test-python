#Ejercicio Nro. 1: Saludo personalizado
nombre = input("Ingrese su nombre: ")
print("Hola, " + nombre + "! Mucho gusto")

#Ejercicio Nro. 2: Cálculo de área de un rectángulo
#Base de un rectángulo: base * altura
base = float(input("Ingrese la base del rectángulo: "))
altura = float(input("Ingrese la altura del rectángulo: "))
area = base * altura
print("El área del rectángulo es: " + str(area))

#Ejercicio Nro. 3: Conversión de temperaturas
#1 Grado Celsius = 32 Grados Fahrenheit.
celsius = float(input("Ingrese la temperatura en grados Celsius: "))   
fahrenheit = (celsius * 9/5) + 32
print("La temperatura en grados Fahrenheit es: " + str(fahrenheit))

#Ejercicio Nro. 4: Cálculo del IMC
#Indice de Masa corporal = peso / (altura^2)
peso = float(input("Ingrese su peso en kilogramos: "))
altura = float(input("Ingrese su altura en metros: "))
imc = peso / (altura ** 2)
print("Su índice de masa corporal (IMC) es: " + str(imc))

#Ejercicio Nro. 5: Conversión de monedas
dolares = float(input("Ingrese la cantidad en dólares: "))
tasa_cambio = float(input("Ingrese la tasa de cambio a euros: "))
euros = dolares * tasa_cambio
print("La cantidad en euros es: " + str(euros))

#Ejercicio Nro. 6: Condicional if-else
numero = int(input("Ingrese un número entero: "))
if numero % 2 == 0:
    print("El número es par.")
else:
    print("El número es impar.")

#Ejercicio Nro. 7: Ciclo while
contador = 1
while contador <= 5:
    print("Contador: " + str(contador))
    contador += 1

#Ejercicio Nro. 8: Ciclo for
for i in range(1, 6):
    print("Número: " + str(i))
    
#Ejercicio Nro. 9: Función para calcular el cuadrado de un número
def calcular_cuadrado(numero):
    return numero ** 2

num = float(input("Ingrese un número: "))
resultado = calcular_cuadrado(num)
print("El cuadrado de " + str(num) + " es: " + str(resultado))

#Ejercicio Nro. 10: Manejo de listas
frutas = []
cantidad = input("¿Cuántas frutas desea ingresar? ")
cantidad = int(cantidad)
for i in range(cantidad):
    fruta = input("Ingrese el nombre de una fruta: ")
    frutas.append(fruta)
print("Las frutas ingresadas son: " + ", ".join(frutas))

#Array
mi_array = [1, 2, 3, 4, 5]
print("Elementos del array: " + str(mi_array))
mi_array.append(6)
print("Array después de agregar un elemento: " + str(mi_array))

mi_array.remove(3)
print("Array después de eliminar un elemento: " + str(mi_array))

print("Longitud del array: " + str(len(mi_array)))
print("Elemento en la posición 2: " + str(mi_array[2]))
mi_array[2] = 10
print("Array después de modificar un elemento: " + str(mi_array))

for elemento in mi_array:
    print("Elemento: " + str(elemento)) 
   




