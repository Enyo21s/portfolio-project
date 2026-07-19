precio = float(input("Ingrese el precio: "))
unidades = int(input("Unidades solicitadas: "))
# Calculamos el subtotal
subtotal = precio * unidades
# Sumamos los impuestos
iva = (subtotal*21)/100
total = subtotal + iva
print(f"Subtotal sin impuestos: ${subtotal}, total con impuestos: ${total}")