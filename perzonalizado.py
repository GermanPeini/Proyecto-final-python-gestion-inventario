
mensaje = "hola mundo"
print(mensaje)

print("===Calcular edad===")

anio_nacimiento = input("ingresa tu año de nacimiento: ")
anio_actual = 2025

edad = anio_actual - anio_nacimiento

dias = edad * 365
horas = dias * 24

print(f"tienes {edad} años", end=' ')
print(f"eso equivale a {dias} dias aproximadamente", end=' ')
print(f"y unas {horas} horas vividas.")

