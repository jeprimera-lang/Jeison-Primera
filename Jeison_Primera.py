def leer_opcion () :
    while True:
        try:
            opcion= int(input("Ingrese opción: "))
        except ValueError:
            print("Debe seleccionar una opción válida")
            continue

        if opcion < 1 or opcion > 6:
            print("Debe seleccionar una opción válida")
            continue

        return opcion
    
def menu_principal () :
    
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio ")
    print("3. Actualizar precio de juego ")
    print("4. Agregar juego ")
    print("5. Eliminar juego ")
    print("6. Salir ")


def stock_plataforma(plataforma, juegos, inventario):
    plataforma = plataforma.strip().lower()
    total_stock = 0

    for codigo in juegos:
        plataforma_juego = juegos[codigo][1].lower()
        if plataforma_juego == plataforma:
            total_stock += inventario[codigo][1]

    print(f"El total de stock disponibles es: {total_stock}")

def busqueda_precio(p_min, p_max, juegos, inventario):
    resultados = []

    for codigo in inventario:
        precio = inventario[codigo][0]
        stock = inventario[codigo][1]

        if p_min <= precio <= p_max and stock != 0:
            titulo = juegos[codigo][0]
            resultados.append(f"{titulo}--{codigo}")

    resultados.sort()

    if len(resultados) == 0:
        print("No hay juegos en ese rango de precios.")
    else:
        print(f"Los juegos encontrados son: {resultados}")

def buscar_codigo(codigo, inventario):
    codigo = codigo .strip() .upper()
    return codigo in inventario

def actualizar_precio(codigo, nuevo_precio, inventario):
    codigo = codigo.strip().upper()

    if buscar_codigo(codigo, inventario):
        inventario[codigo][0] = nuevo_precio
        return True

    return False

def validar_texto(texto):
    return texto.strip() != ""


def validar_clasificacion(clasificacion):
    return clasificacion in ("E", "T", "M")


def validar_multiplayer(valor):
    return valor in ("s", "n")


def validar_precio(precio):
    return precio > 0


def validar_stock(stock):
    return stock >= 0

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion,
                   multiplayer, editor, precio, stock, juegos, inventario):
    codigo = codigo.strip().upper()

    if codigo in juegos:
        return False

    es_multiplayer = True if multiplayer == "s" else False

    juegos[codigo] = [titulo, plataforma, genero, clasificacion,
                       es_multiplayer, editor]
    inventario[codigo] = [precio, stock]

    return True

def eliminar_juego(codigo, juegos, inventario):
    codigo = codigo.strip().upper()

    if buscar_codigo(codigo, inventario):
        del juegos[codigo]
        del inventario[codigo]
        return True

    return False


def main():
    juegos = {
        "G001": ["Eclipse Runner", "PC", "accion", "T", True, "NovaStudio"],
        "G002": ["Puzzle Atlas", "Switch", "puzzle", "E", False, "BrightWorks"],
        "G003": ["Sky Legends", "PS5", "aventura", "T", True, "OrionGames"],
        "G004": ["Racing Pulse", "PC", "carreras", "E", True, "VelocityLab"],
        "G005": ["Mystic Farm", "Switch", "simulacion", "E", False, "GreenSeed"],
        "G006": ["Shadow Tactics", "Xbox", "estrategia", "M", False, "IronGate"],
    }

    inventario = {
        "G001": [9990, 7],
        "G002": [19990, 0],
        "G003": [42990, 3],
        "G004": [14990, 5],
        "G005": [17990, 9],
        "G006": [39990, 2],
    }

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            plataforma = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plataforma, juegos, inventario)

        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                except ValueError:
                    print("Debe ingresar valores enteros")
                    continue

                if p_min < 0 or p_max < 0 or p_min > p_max:
                    print("Debe ingresar valores enteros")
                    continue

                break

            busqueda_precio(p_min, p_max, juegos, inventario)

        elif opcion == 3:
            while True:
                codigo = input("Ingrese código del juego: ")

                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                except ValueError:
                    print("Debe ingresar un valor entero")
                    continue

                if nuevo_precio <= 0:
                    print("El precio debe ser un entero positivo")
                    continue

                if actualizar_precio(codigo, nuevo_precio, inventario):
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                respuesta = input("¿Desea actualizar otro precio (s/n)?: ")
                if respuesta.strip().lower() != "s":
                    break
                
        elif opcion == 4:
            codigo = input("Ingrese código del juego: ")
            titulo = input("Ingrese título: ")
            plataforma = input("Ingrese plataforma: ")
            genero = input("Ingrese género: ")
            clasificacion = input("Ingrese clasificación: ")
            multiplayer = input("¿Es multiplayer? (s/n): ")
            editor = input("Ingrese editor: ")

            precio_valido = True
            stock_valido = True

            try:
                precio = int(input("Ingrese precio: "))
            except ValueError:
                precio = None
                precio_valido = False

            try:
                stock = int(input("Ingrese stock: "))
            except ValueError:
                stock = None
                stock_valido = False