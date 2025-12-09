print("¡Bienvenido al sistema de gestión de productos!")

productos = []

while True:
    print("\n" + "=" * 40)
    print("Sistema de Gestión de Productos")
    print("1. Agregar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. Salir")
    print("=" * 40)

    opcion = input("\nSeleccione una opción (1-5): ").strip()

    if opcion == "1":
        print("\n--- Agregar producto ---")

        # Ingresar y validar nombre
        nombre = input("Ingrese el nombre del producto: ").strip()
        while nombre == "":
            print("Error: el nombre no puede estar vacío.")
            nombre = input("Ingrese el nombre del producto: ").strip()

        # Ingresar y validar categoría
        categoria = input("Ingrese la categoría del producto: ").strip()
        while categoria == "":
            print("Error: la categoría no puede estar vacía.")
            categoria = input("Ingrese la categoría del producto: ").strip()

        # Ingresar y validar precio
        precio_str = ""
        while not precio_str.isdigit():
            precio_str = input("Ingrese el precio del producto (solo números sin centavos): ").strip()
            if not precio_str.isdigit():
                print("Error: debe ingresar un número válido.")
        precio = int(precio_str)

        productos.append([nombre, categoria, precio])
        print("Producto agregado correctamente.")

    elif opcion == "2":
        print("\n--- Productos registrados ---")
        if len(productos) == 0:
            print("No hay productos registrados en la tienda.")
        else:
            for i, producto in enumerate(productos, start=1):
                print(f"{i}. Nombre: {producto[0]}")
                print(f"   Categoría: {producto[1]}")
                print(f"   Precio: ${producto[2]}")
                print("-" * 30)

    elif opcion == "3":
        print("\n--- Buscar producto ---")
        if len(productos) == 0:
            print("No hay productos para buscar.")
        else:
            busqueda = input("Ingrese el nombre del producto a buscar: ").strip().lower()
            if busqueda == "":
                print("Error: debe ingresar un nombre.")
            else:
                encontrados = []
                for i, producto in enumerate(productos, start=1):
                    if busqueda in producto[0].lower():
                        encontrados.append((i, producto))
                if len(encontrados) > 0:
                    print(f"\nSe encontraron {len(encontrados)} coincidencia(s):\n")
                    for pos, prod in encontrados:
                        print(f"{pos}. Nombre: {prod[0]}, Categoría: {prod[1]}, Precio: ${prod[2]}")
                else:
                    print("No se encontraron productos con ese nombre.")

    elif opcion == "4":
        print("\n--- Eliminar producto ---")
        if len(productos) == 0:
            print("No hay productos para eliminar.")
        else:
            for i, producto in enumerate(productos, start=1):
                print(f"{i}. {producto[0]}")

            eliminar_str = input("Ingrese el número del producto que desea eliminar: ").strip()
            if eliminar_str.isdigit():
                eliminar = int(eliminar_str)
                if 1 <= eliminar <= len(productos):
                    eliminado = productos.pop(eliminar - 1)
                    print(f"Producto '{eliminado[0]}' eliminado correctamente.")
                else:
                    print("Error: número fuera de rango.")
            else:
                print("Error: debe ingresar un número válido.")

    elif opcion == "5":
        print("Gracias por usar nuestro sistema. ¡Hasta luego!")
        break
    else:
        print("Opción no válida. Ingrese un número del 1 al 5.")