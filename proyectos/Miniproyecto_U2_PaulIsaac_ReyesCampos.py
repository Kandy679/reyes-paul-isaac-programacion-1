## Nombre: Paul Isaac Reyes Campos ##
## Este codigo simula un programa que registra varios productos de una compra, valida los datos capturados y muestra un ticket final con subtotal, IVA y total. ##

## Definir la constante el IVA ##
IVA = 0.16

## Preguntarle al usuario sobre la cantidad de productos que desea comprar ##
texto_cantidad = input("¿Cuantos productos desea comprar?: ")
while not texto_cantidad.isdigit() or int(texto_cantidad) == 0:
    print("Error: escriba un numero entero mayor que 0.")
    texto_cantidad = input("¿Cuantos productos desea comprar?: ")

cantidad_de_productos = int(texto_cantidad)
productos = []

## Preguntarle al usuario la descripcion del producto ##
for numero in range(1, cantidad_de_productos + 1):
    print(f"\n--- Producto {numero} de {cantidad_de_productos} ---")

    ## Nombre: no puede quedar vacio ##
    nombre_del_producto = input("Introduzca el nombre del producto: ").strip()
    while nombre_del_producto == "":
        print("Error: el nombre no puede estar vacio.")
        nombre_del_producto = input("Introduzca el nombre del producto: ").strip()

    ## Precio: debe poder convertirse a numero y ser mayor que 0 ##
    precio_del_producto = None
    while precio_del_producto is None:
        texto_precio = input("Escriba el precio del producto: $")
        try:
            precio_ingresado = float(texto_precio)
            if precio_ingresado > 0:
                precio_del_producto = precio_ingresado
            else:
                print("Error: el precio debe ser mayor que 0.")
        except ValueError:
            print(f"Error: '{texto_precio}' no es un numero valido.")

    ## Unidades: deben ser un entero mayor que 0 ##
    cuantos_productos = 0
    while cuantos_productos == 0:
        texto_unidades = input("Especifique cuantas unidades llevara: ")
        if texto_unidades.isdigit() and int(texto_unidades) > 0:
            cuantos_productos = int(texto_unidades)
        else:
            print("Error: las unidades deben ser un entero mayor que 0.")

    ## Subtotal de este producto ##
    subtotal_producto = precio_del_producto * cuantos_productos
    productos.append((nombre_del_producto, precio_del_producto, cuantos_productos, subtotal_producto))

## ==================== CALCULOS: SUBTOTAL GENERAL, IVA Y TOTAL ==================== ##
subtotal_general = 0
for producto in productos:
    subtotal_general += producto[3]

iva_a_pagar = subtotal_general * IVA
total_a_pagar = subtotal_general + iva_a_pagar

## ==================== TICKET FINAL ==================== ##
ancho = 54
print("\n" + "=" * ancho)
print("TICKET DE COMPRA".center(ancho))
print("=" * ancho)
print(f"{'Producto':<22}{'Cant.':>6}{'Precio':>12}{'Subtotal':>14}")
print("-" * ancho)
for nombre, precio, unidades, subtotal in productos:
    print(f"{nombre[:21]:<22}{unidades:>6}{'$' + format(precio, ',.2f'):>12}{'$' + format(subtotal, ',.2f'):>14}")
print("-" * ancho)
print(f"{'Subtotal:':<40}{'$' + format(subtotal_general, ',.2f'):>14}")
print(f"{'IVA (16%):':<40}{'$' + format(iva_a_pagar, ',.2f'):>14}")
print(f"{'TOTAL A PAGAR:':<40}{'$' + format(total_a_pagar, ',.2f'):>14}")
print("=" * ancho)
print("Gracias por su compra".center(ancho))