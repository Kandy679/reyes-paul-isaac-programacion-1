for _ in range(5):
    print("HelloWorld")

## while ##
contador = 0
while contador< 5:
    print(contador)
    contador = contador+1

clave="12345"
while clave !="hola":
    clave=input("ingrese clave: ")
print("clave correcta")

##break sirve para romper el bucle

while True:
    print("se ejecuta al menos una vez")
    user_input = input("¿quieres continuar? (y/n):")
    if user_input.lower() != 'y':#upper()
        break
##lower sirve para convertir las letras mayusculas en minusculas

contador = 0 
for _ in range(5):
    contador = contador+1
print(contador)

precios = [50,120,30]
total=0
for precio in precios :
    total = total + precio
print(total)

##in recorre posicion por posicion de una lista

## for ##
precios = [50, 120, 30]
total = 0
for precio in precios:
	total = total + precio
print(total)

## Matrices ##
matriz = [
	[1, 2, 3],
	[4, 5, 6]
]

print(matriz[0][1])

## append agrega el valor hasta el final de la lista, insert especifica la coordenada ##
frutas = ["manzana", "pera"]
frutas.append("uva")
frutas.insert(1, "kiwi")
frutas.append(input("Ingresa una fruta: "))
print(frutas)

## remove elimina por valor, pop por coordenada ##
frutas.remove("pera")
frutas.pop(0)
del	frutas[0]
print(frutas)

## in comprueba si esta en la matriz, index te especifica su posicion ##
frutas = ["manzana", "pera", "uva"]
print("pera" in frutas)
print(frutas.index("uva"))