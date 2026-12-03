## Ejercicio 1##

edad = int(input("Ingrese su edad: "))
if edad >18: 
    print("Usted es un adulto ")
elif edad >13:
    print("Usted es un adolecente")
else:
    print("Ustes es un niño")

## Ejercico 2##


usuario = input("Ingrese el usuario  " )
contraseña = input("Ingrese la contraseña  " )
if usuario == "Kandy" and contraseña == "1234":
    print("Sesion Iniciada")
elif usuario == "Kandy" and contraseña != "1234":
    print("Contraseña incorrecta, intente de nuevo")
else:
    print("Usuario no encontrado, intentelo nuevamente")

## Ejercicio 3##

kg=int(input("Ingresa el peso de tu producto en kilogramos " ))
if kg > 10:
    print("El paquete cuesta $135 por el descuento del 10%")
elif kg > 5:
    print("El paquete cuesta $150")
elif kg >1:
    print("el paquete cuesta $90")
elif kg >0:
    print("el paquete cuesta $50")
else:
    print("Dato invalido, favor de especificar el peso correctamente")


## Ejercicio 4##

temperatura = int(input("Ingrese la temperatura del ambiente en grados "))
if temperatura >24:
    print("La temperatura muestra que hace calor")
elif temperatura >9 and temperatura < 25:
    print("La temperatura muestra que esta templado")
elif temperatura < 10:
    print("La temperatura es fria")
else:
    print("Dato invalido")

## Ejercicio 5##

calificacion = int(input("Ingrese la calificacion: "))
if calificacion >89:
    print("La calificacion es A")
elif calificacion > 79:
    print("La calificacion es B")
elif calificacion > 69:
    print("La calificacion es C")
elif calificacion > 59:
    print("La calificacion es D")
else:
    print("La calificacion es F")


## Ejercicio 6##

compra = int(input("Ingrese el precio del articulo: "))

if compra > 499:
    print("El articulo tiene 20% de descuento")
    precio_des = compra*0.20
    precio_final = compra-precio_des
    print("El precio del articulo seria ",precio_final)
elif compra >199:
    print("El articulo tiene 10% de descuento")
    precio_des = compra*0.10
    precio_final = compra-precio_des
    print("El precio del articulo seria ",precio_final)
else:
    
    print("Este articulo no cuenta con descuento, el total seria de:",compra)


## Ejercicio 7##

numero = int(input("Ingrese un numero para saber si entra en el rango: "))

if 1<= numero <=100:
    print("El numero  esta en el rango correspondiente ")
else:
    print("El numero no esta en el rango correspondiente")


## Ejercicio 8##
print("Debe ingresar el peso del producto unicamente usando numeros")
peso = float(input("Ingrese su peso en kg "))
estatura = float(input("ingrese su estatura en metros "))
imc = peso/estatura**2

if imc > 29:
    print("Su IMC es de: ", imc , ", acuda a su especialista de confianza")
elif imc > 24.9 and imc <30:
    print("Su IMC es de ", imc, ", debera acudir con un especialista")
elif imc > 18.5 and imc <25:
    print("Su IMC es de:", imc, ", usted esta en las condiciones aceptables")
else:
    print("Su IMC es de: ", imc ,", consulte con un especialista")

## Ejercicio 9##

consumo = float(input("Ingrese el consumo mensual de electricidad en kwh "))

if consumo <150:
    costo=consumo*1.20
elif consumo < 300:
    costo = 150*1.20+(consumo-150)*1.80
else:
     costo = 150 * 1.20 + 150 * 1.80 + (consumo - 300) * 2.50
print("El consumo es ",consumo ,"kwh")
print("El costo total es de", costo )