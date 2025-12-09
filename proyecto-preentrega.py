print ("¡Bienvenido al sistema de gestion de productos!")

productos = []



while True:
    print("\n" + "="*40)
    print("sistema de gestion e productos")
    print("1. Agregar producto")
    print("2. Mostrar producto")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. salir")
    print("="*40)
    
    opcion = input("\nSeleccione una opcion (1-5):").strip()

if opcion == "1":
    Print("\n --- Agregar producto ---")
#agregar producto


#validar precio

    precio_str = ""

    while not precio_str.isdigit():
        precio_str = input("ingrese el precio del preoducto (solo numeros sin centavos):").strip() # genera que no tenga espacios entre los numeros 
        if not precio_str.isdigit():
            print("error: debe ingresar un numero valido")

    precio = int(precio_str)

    productos.apend([nombre,categoria,precio])
    print(f"\nProducto OK")

#mostrar productos
elif opcion == "2":
    print("\n --- productos registrados---")

    if len(productos) == 0:
        print("No hay productos registrados en nuestra tienda")
    else:
        print(f"\nTotal de productos: {len(productos)} \n")

        contador = 1
        for producto in productos:
            nombre = producto[0]
            categoria = producto[1]
            precio = producto[2]
            print(f"{contador}. Nombre: {nombre}")
            print(f" Categoria: {categoria}")
            print(f" Precio: {precio}")
            print("="*30)

elif opcion == "3":
    print("\n --- buscar producto ---")

    if len(productos) == 0:
        print("no hay productos a buscar")
    else:
        busqueda = input("ingrese el nombre del producto a buscar: ").strip().lower()

        if busqueda == "":
            print("error: debe ingresar un nombre.")
        else:
            encontrados = []
            contador = 1
            for producto in productos:
                nombre = producto[0].lower()
                if busqueda in nombre:
                    encontrados.append([contador,producto])
                contador += 1            
            if len(encontrados) > 0:
                print(f"\n se encontraron {len(encontratos)} coincidencia(s): \n")
                for elemento in encontrados:
                    posicion = elemento[0]
                    producto = elemento[1]
                    