juegos = {
'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}

inventario = {
'G001': [9990, 7],
'G002': [19990, 0],
'G003': [42990, 3],
'G004': [14990, 5],
'G005': [17990, 9],
'G006': [39990, 2],
}

def leer_opcion():
    while True:
        try:
            opcion_str = input("Ingrese opción: ")
            opcion = int(opcion_str)
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def buscar_codigo(codigo):
    return codigo.upper() in [k.upper() for k in inventario()]

def obtener_clave_real(codigo):
    for k in inventario():
        if k.upper() == codigo.upper():
            return k
    return None

def stock_plataforma(plataforma):
    total_stock = 0
    plat_buscada = plataforma.strip().upper()
    
    for cod_juego, datos in juegos.items():
        plat_juego = datos[1].strip().upper()
        if plat_juego == plat_buscada:
            if cod_juego in inventario:
                total_stock += inventario[cod_juego][1]
                
    print(f"El total de stock disponibles es: {total_stock}")

def busqueda_precio(p_min, p_max):
    resultados = []
    for cod_juego, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        
        if p_min <= precio <= p_max and stock > 0:
            titulo = juegos[cod_juego][0]
            resultados.append(f"{titulo}--{cod_juego}")
            
    if resultados:
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")
    else:
        print("No hay juegos en ese rango de precios.")

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo):
        clave_real = obtener_clave_real(codigo)
        inventario[clave_real][0] = nuevo_precio
        return True
    return False

def eliminar_juego(codigo):
    if buscar_codigo(codigo):
        clave_real = obtener_clave_real(codigo)
        del juegos[clave_real]
        del inventario[clave_real]
        return True
    return False

def validar_codigo(codigo):
    if not codigo or codigo.isspace():
        return False
    if buscar_codigo(codigo):
        return False
    return True

def validar_titulo(titulo):
    return bool(titulo and not titulo.isspace())

def validar_plataforma(plataforma):
    return bool(plataforma and not plataforma.isspace())

def validar_genero(genero):
    return bool(genero and not genero.isspace())

def validar_clasificacion(clasificacion):
    return clasificacion in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    return multiplayer.lower() in ['s', 'n']

def validar_editor(editor):
    return bool(editor and not editor.isspace())

def validar_precio(precio):
    try:
        val = int(precio)
        return val > 0
    except ValueError:
        return False

def validar_stock(stock):
    try:
        val = int(stock)
        return val >= 0
    except ValueError:
        return False

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    
    if buscar_codigo(codigo):
        return False
        
    cod_upper = codigo.upper()
    multi_bool = True if multiplayer.lower() == 's' else False
    
    juegos[cod_upper] = [titulo, plataforma, genero, clasificacion, multi_bool, editor]
    inventario[cod_upper] = [int(precio), int(stock)]
    return True

def main():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Stock por plataforma")
        print("2. Búsqueda de juegos por rango de precio")
        print("3. Actualizar precio de juego")
        print("4. Agregar juego")
        print("5. Eliminar juego")
        print("6. Salir")
        print("=====================================")
        
        opcion = leer_opcion()
        
        if opcion == 1:
            plat = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plat)
            
        elif opcion == 2:
            while True:
                try:
                    p_min_str = input("Ingrese precio mínimo: ")
                    p_min = int(p_min_str)
                    p_max_str = input("Ingrese precio máximo: ")
                    p_max = int(p_max_str)
                    
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        busqueda_precio(p_min, p_max)
                        break
                    else:
                        print("Debe ingresar rangos válidos (mayores a cero y p_min <= p_max)")
                except ValueError:
                    print("Debe ingresar valores enteros")
                    
        elif opcion == 3:
            while True:
                cod = input("Ingrese código del juego: ")
        
                while True:
                    np_str = input("Ingrese nuevo precio: ")
                    try:
                        nuevo_precio = int(np_str)
                        if nuevo_precio > 0:
                            break
                        else:
                            print("El precio debe ser un número entero positivo.")
                    except ValueError:
                        print("El precio debe ser un número entero positivo.")
                
                
                if actualizar_precio(cod, nuevo_precio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                    
                resp = input("¿Desea actualizar otro precio (s/n)?: ").lower()
                if resp == 'n':
                    break
                    
        elif opcion == 4:
            cod = input("Ingrese código del juego: ")
            tit = input("Ingrese título: ")
            plat = input("Ingrese plataforma: ")
            gen = input("Ingrese género: ")
            clas = input("Ingrese clasificación: ")
            mult = input("¿Es multiplayer? (s/n): ")
            edit = input("Ingrese editor: ")
            prec = input("Ingrese precio: ")
            stk = input("Ingrese stock: ")
            
            
            if not validar_codigo(cod):
                print("Error: El código no puede estar vacío, contener solo espacios o ya existe.")
            elif not validar_titulo(tit):
                print("Error: El título no puede estar vacío o contener solo espacios.")
            elif not validar_plataforma(plat):
                print("Error: La plataforma no puede estar vacía o contener solo espacios.")
            elif not validar_genero(gen):
                print("Error: El género no puede estar vacío o contener solo espacios.")
            elif not validar_clasificacion(clas):
                print("Error: La clasificación debe ser exactamente 'E', 'T' o 'M'.")
            elif not validar_multiplayer(mult):
                print("Error: Multiplayer debe responderse con 's' o 'n'.")
            elif not validar_editor(edit):
                print("Error: El editor no puede estar vacío o contener solo espacios.")
            elif not validar_precio(prec):
                print("Error: El precio debe ser un número entero mayor que cero.")
            elif not validar_stock(stk):
                print("Error: El stock debe ser un número entero mayor o igual a cero.")
            else:
                
                if agregar_juego(cod, tit, plat, gen, clas, mult, edit, prec, stk):
                    print("Juego agregado")
                else:
                    print("El código ya existe")
                    
        elif opcion == 5:
            cod = input("Ingrese código del juego que desea eliminar: ")
            if eliminar_juego(cod):
                print("Juego eliminado")
            else:
                print("El código no existe")
                
        elif opcion == 6:
            print("Programa finalizado.")
            break

if __name__ == "__main__":
    main()