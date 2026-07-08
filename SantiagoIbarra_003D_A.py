#SantiagoIbarra_003D_A

#Programa principal:

#Menú
def menu():
    print("""
        ========== MENÚ PRINCIPAL ==========
        1. Stock por plataforma
        2. Búsqueda de juegos por rango de precio
        3. Actualizar precio de juego
        4. Agregar juego
        5. Eliminar juego
        6. Salir
        =====================================
          """)
    opc = input("Ingrese su opción: ")
    return opc

#1.- Stock por plataforma:
def cantidadxPlataforma(misJuegos, miInventario):
    totalStock = 0
    plataforma = input("Ingrese el nombre de la plataforma: ")
    for clave, valor in misJuegos.items():
        if plataforma.lower() == valor[1].lower():
            totalStock += miInventario[clave][1]
    if totalStock != 0:
        print(f"Plataforma encontrada:\nNombre: {valor[1]}.\nStock de la plataforma: {totalStock}.")
    else:
        print(f"No se encontró stock disponible de la plataforma {plataforma}.")

#2.-Búsqueda de juegos por rango de precio:
def buscarxPrecios(misJuegos, miInventario):
    encontrado = False
    precioMin = validaNro(int, "Ingrese el precio mínimo de su rango: $", "Debe ingresar valores enteros:", "El precio mínimo debe ser un número.", 0)
    precioMax = validaNro(int, "Ingrese el precio máximo de su rango: $", "Debe ingresar valores enteros:", "El precio máximo debe ser un número.", precioMin)
    for clave, valor in miInventario.items():
        if precioMin <= valor[0] and precioMax >= valor[0] and valor[1] > 0:
            print(f"Encontrado:\nTitulo: {misJuegos[clave][0]}.\nCódigo: {clave}.\nPrecio: ${valor[0]}.")
            encontrado = True
    if not encontrado:
        print("No hay juegos en ese rango de precios.")

#3.- Actualizar precio de juego:
def actualizarPrecio(miInventario):   
    noexiste = True
    opcion = validaNro(int, "¿Desea actualizar algún precio?\n1.- Si.\n2.- No.\n-->", "Opción no válida.", "Opción debe ser un número.", 1, 2)
    
    if opcion == 1:    
        while noexiste:
            codigo = input("Ingrese el código del juego: ").upper()
            if codigo in miInventario:
                noexiste = False
            else:
                print("El código no existe.")
        newPrecio = validaNro(int, "Ingrese el nuevo precio del juego: $", "El nuevo precio debe ser mayor que cero.", "El nuevo precio debe ser un número.", 1)
        miInventario[codigo][0] = newPrecio
        print("Precio actualizado correctamente.")     
    elif opcion == 2:
        print("Usted no actualizó ningún precio.")
               
#4.- Agregar juego:
def agregarJuego(misJuegos, miInventario):
    codigo = []
    while True:
        try:
            codigo = input("Ingrese el código del juego a agregar: ")
            if " " not in codigo and not len(codigo) == 0 and codigo not in misJuegos:
                break
            else:
                print("El código no debe contener espacios y no debe estar en el inventario existente.")
        except:
            print("El código no debe contener espacios y no debe estar en el inventario existente.")
    titulo = ""
    while True:
        try:
            titulo = input("Ingrese el título del juego a agregar: ")
            if " " not in titulo and not len(titulo) == 0:
                break
            else:
                print("El título no debe contener espacios.")
        except:
            print("El título no debe contener espacios.")
    plataforma = ""
    while True:
        try:
            plataforma = input("Ingrese la plataforma del juego a agregar: ")
            if " " not in plataforma and not len(plataforma) == 0:
                break
            else:
                print("La plataforma no debe contener espacios.")
        except:
            print("La plataforma no debe contener espacios.")
    genero = ""
    while True:
        try:
            genero = input("Ingrese el género del juego a agregar: ")
            if " " not in genero and not len(genero) == 0:
                break
            else:
                print("El género no debe contener espacios.")
        except:
            print("El género no debe contener espacios.")
    clasificacion = ""
    while True:
        try:
            clasificacion = input("Ingrese la clasificación del juego: ").upper()
            if clasificacion == "E" or clasificacion == "T" or clasificacion == "M":
                break
            else:
                print("La clasificación debe ser E, T o M.")
        except:
            print("La clasificación debe ser E,T o M.")
    multiplayer = ""
    multiplayer = input("¿Posee multijugador? (s/n): ").upper()
    if multiplayer == "S":
        multiplayer = True
    else:
        multiplayer = False
    editor = ""
    while True:
        try:
            editor = input("Ingrese el editor del juego a agregar: ")
            if " " not in editor and not len(editor) == 0:
                break
            else:
                print("El editor no debe contener espacios.")
        except:
            print("El editor no debe contener espacios.")
    
    precio = validaNro(int, "Ingrese el precio del juego: $", "El precio debe ser mayor que cero.", "El precio debe ser un número.", 1)
    stock = validaNro(int, "Ingrese el stock del juego: ", "El stock debe ser igual o mayor que cero.", "El stock debe ser un número.", 0)

    codigo = [titulo, plataforma, genero, clasificacion, multiplayer, editor]
    codigo.append(misJuegos)
    
    
    codigo = [precio, stock]
    codigo.append(miInventario)

    return misJuegos and miInventario

#5.- Eliminar juego:
def eliminarJuego(misJuegos, miInventario):
    encontrado = False
    codigo = input("Ingrese el código del juego: ").upper()
    if codigo in misJuegos and miInventario:
        misJuegos.pop(codigo)
        miInventario.pop(codigo)
        encontrado = True
        print("Juego eliminado.")
    if not encontrado:
        print("El código no existe.")

#Mi validador de números
def validaNro(tipo, msj, msjError, msjExc, nroMin = None, nroMax = None):
    repite = True
    while repite:
        try:
            nro = tipo(input(msj))
            if nroMin != None and nroMax != None:
                if nro >= nroMin and nro <= nroMax:
                    repite = False
                else:
                    print(msjError)
            elif nroMin != None:
                if nro >= nroMin:
                    repite = False
                else:
                    print(msjError)
            elif nroMax != None:
                if nro <= nroMax:
                    repite = False
                else:
                    print(msjError)
            else:
                repite = False
        except:
            print(msjExc)
    return nro

#misJuegos
juegos = {
'G001': ["Eclipse Runner", "PC", "accion", "T", True, "NovaStudio"],
'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}

#miInventario
inventario = {
'G001': [9990, 7],
'G002': [19990, 0],
'G003': [42990, 3],
'G004': [14990, 5],
'G005': [17990, 9],
'G006': [39990, 2]
}

opc = ""
while opc != "6":
    opc = menu()
    if opc == "1":
        cantidadxPlataforma(juegos, inventario)
    elif opc == "2":
        buscarxPrecios(juegos, inventario)
    elif opc == "3":
        actualizarPrecio(inventario)
    elif opc == "4":
        agregarJuego(juegos, inventario)
    elif opc == "5":
        eliminarJuego(juegos, inventario)
    elif opc == "6":
        print("Programa finalizado.")
        print(juegos)
    else:
        print("Opción no válida.")

                
            