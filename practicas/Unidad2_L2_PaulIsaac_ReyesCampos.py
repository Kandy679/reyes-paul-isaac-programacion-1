## Ejercicio 1 ##

numero = 7
par= numero % 2 ==0
print("El numero(",par,")es par")

## Ejercicio 2 ##

numero="5"
numero2="3"
sumatexto= numero + numero2
print(f"sin convertir: {numero} + {numero2} = {sumatexto}")
resultado_con_numero=int(numero)+int(numero2)
print(f"El resultado de la suma es {resultado_con_numero}")

## Ejercicio 3 ##
nombre = "Kandy"
edad = 20
estatura = 1.73
es_estudiante = True
print("Reporte")
print("Nombre:", nombre, type(nombre))
print("Edad:", edad, type(edad))
print("Estatura:", estatura, type(estatura))
print("Es estudiante:", es_estudiante, type(es_estudiante))

## Ejercicio 4 ##
v1 = 5
v2 = 5
print(f" {v1}+{v2} es {v1+v2}")
print(f" {v1}-{v2} es {v1-v2}")
print(f" {v1}*{v2} es {v1*v2}")
print(f" {v1}/{v2} es {v1/v2}")

## Ejercicio 5 ##
v1= 5
v2= 5
print("Divison:",v1/v2)
print("Residuos:",v1%v2)


## Ejercicio 6 ##
## Con numeros distintos ##
a = 10
b = 5
mayor = a > b
menor = a < b
igual = a == b
distinto = a != b
print(f"{a} > {b} es {mayor}")
print(f"{a} < {b} es {menor}")
print(f"{a} == {b} es {igual}")
print(f"{a} != {b} es {distinto}")

## Con numeros iguales ##
a = 10
b = 10
mayor = a > b
menor = a < b
igual = a == b
distinto = a != b
print(f"{a} > {b} es {mayor}")
print(f"{a} < {b} es {menor}")
print(f"{a} == {b} es {igual}")
print(f"{a} != {b} es {distinto}")


## Ejercicio 7 ##
edad = 18
Altura = 1.60
es_mayor_de_edad = edad >=18
es_alto = Altura <=1.170
es_mayor_de_edad_y_alto = es_mayor_de_edad and es_alto
es_mayor_de_edad_o_alto = es_mayor_de_edad or es_alto
es_mayor_de_edad_no = not es_mayor_de_edad

print(f"es mayor de edad: {es_mayor_de_edad}")
print(f"es alto: {es_alto}")
print(f"es mayor de edad y alto: {es_mayor_de_edad_y_alto}")
print(f"es mayor de edad o alto: {es_mayor_de_edad_o_alto}")
print(f"no es mayor de edad: {es_mayor_de_edad_no}")

## Ejercicio 8 ##
v1 = 7
v2 = 8
v3 = 8
promedio = (v1 + v2 + v3)/3
positivo = promedio >= 6 
print(f"Calificaciones: {v1}, {v2}, {v3}")
print(f"Promedio: {promedio}")
print(f"Bien, está aprobado: {positivo}")

v1 = 6
v2 = 5
v3 = 4
promedio = (v1 + v2 + v3)/3
positivo = promedio >= 6 
print(f"Calificaciones: {v1}, {v2}, {v3}")
print(f"Promedio: {promedio}")
print(f"Bien, está aprobado: {positivo}")

## Ejercicio 9 ##

## Variante 1 ##
edad = 18
nacionalidad = "mexicana"
es_elegible= edad >=17 and nacionalidad == "mexicana"
es_elegible_or = edad > 17 or nacionalidad == "mexicana"
print(f"edad: {edad}")
print(f"nacionalidad: {nacionalidad}")
print(f"es elegible: {es_elegible}")
print(f"es elegible or: {es_elegible_or}")

## Variante 2 ##

edad = 15
nacionalidad = "mexicana"
es_elegible= edad >=17 and nacionalidad == "mexicana"
es_elegible_or = edad > 17 or nacionalidad == "mexicana"
print(f"edad: {edad}")
print(f"nacionalidad: {nacionalidad}")
print(f"es elegible: {es_elegible}")
print(f"es elegible or: {es_elegible_or}")

## Variante 3 ##

edad = 25
nacionalidad = "francesa"
es_elegible= edad >=17 and nacionalidad == "mexicana"
es_elegible_or = edad > 17 or nacionalidad == "mexicana"
print(f"edad: {edad}")
print(f"nacionalidad: {nacionalidad}")
print(f"es elegible: {es_elegible}")
print(f"es elegible or: {es_elegible_or}")

## Variante 4 ##

edad = 15
nacionalidad = "nicaraguense"
es_elegible= edad >=17 and nacionalidad == "mexicana"
es_elegible_or = edad > 17 or nacionalidad == "mexicana"
print(f"edad: {edad}")
print(f"nacionalidad: {nacionalidad}")
print(f"es elegible: {es_elegible}")
print(f"es elegible or: {es_elegible_or}")
