def buscar_codigo(diccionario, codigo):
    codigo = codigo.upper()
    for clave in diccionario:
        if clave.upper() == codigo:
            return True
    return False

def validar_texto(categoria):
    if categoria != "":
        return True
    else:
        return False


def validar_texto(nombre):
    if nombre != "":
        return True
    else:
        return False

def validar_es_electrica(es_electrica):
    if es_electrica=="s":
        return True
    else:
        return False


def validar_precio(precio):
    if precio>0:
        return True
    else:
        return False

def validar_unidades(unidades):
    if unidades>=0:
        return True
    else:
        return False


def unidades_categoria(herramientas, bodega, categoria):

    total = 0
    for codigo in herramientas:
        if herramientas[codigo][1].lower() == categoria.lower():
            total += bodega[codigo][1]
    print("Total de unidades disponibles:", total)


def busqueda_precio(herramientas, bodega, p_min, p_max):
    lista = []
    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        if p_min <= precio <= p_max and unidades != 0:
            nombre = herramientas[codigo][0]
            lista.append(nombre + "--" + codigo)
    lista.sort(key=lambda elemento: elemento.split("--")[0].lower())
    if len(lista) > 0:
        print("\nHerramientas encontradas:")
        for elemento in lista:
            print(elemento)
    else:
        print("no hay herramientas en ese rango de precios")


def actualizar_precio(bodega, codigo, nuevo_precio):
    codigo = codigo.upper()
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevo_precio
        return True
    else:
        print("el codigo no existe")
        return False

def agregar_herramienta(herramientas, bodega, codigo, nombre,
                        categoria, subcategoria, marca, pais_origen,
                        es_electrica, precio, unidades):
    codigo = codigo.upper()
    if buscar_codigo(herramientas, codigo):
        return False
    if es_electrica.lower() == "s":
        electrica = True
    else:
        electrica = False
    herramientas[codigo] = [
        nombre,
        categoria,
        subcategoria,
        marca,
        pais_origen,
        electrica
    ]
    bodega[codigo] = [precio, unidades]
    return True

def eliminar_herramienta(herramientas, bodega, codigo):
    codigo = codigo.upper()
    if buscar_codigo(herramientas, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True
    else:
        return False

def leer_opcion():
    opcion=0
    while opcion<1 or opcion>6:
        try:
            opcion=int(input("ingrese una opcion 1-6: "))
            if opcion<1 or opcion>6:
                print("Error ingrese una opcion valida 1-6")
        except ValueError:
            print("Error: ingrese una opcion valida 1-6")
            opcion=0
        return opcion

herramientas={
    "H001": ["taladro percutor", "electrica", "taladro", "bosch", "alemania", True],
    "H002": ["martillo carpintero", "manual", "martillo", "stanley", "USA", False],
    "H003": ["Sierra circular", "electrica", "sierra", "dewalt", "USA", True],
    "H004": ["nivel laser", "medicion", "nivel", "leica", "Suiza", True],
    "H005": ["juego llaves", "manual", "llave", "tramontina","Brasil", False],
    "H006": ["Lijadora orbital", "electrica", "lijadora", "makita", "Japon", True]
}

bodega={
    "H001": [89990, 8],
    "H002": [12990, 15],
    "H003": [149990, 3],
    "H004": [199990, 0],
    "H005": [34990, 6],
    "H006": [79990, 4]
}

opcion=0
while opcion!=6:
    print("\n========MENU PRINCIPAL========")
    print("1. unidades por categoria")
    print("2. busqueda de herramientas por rango de precio")
    print("3. actualizar precio de herramienta")
    print("4. agregar herramienta")
    print("5. eliminar herramienta")
    print("6. salir")
    print("================================")
    opcion= leer_opcion()
    if opcion == 1:
            categoria = input("Ingrese la categoria: ")
            if validar_texto(categoria):
                unidades_categoria(herramientas, bodega, categoria)
            else:        
                print("La categoria no puede estar vacia")

    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio minimo: "))
                p_max = int(input("Ingrese precio maximo: "))
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break
                else:
                    print("el precio minimo debe ser mayor o igual a cero y menor o igual al precio maximo")
            except ValueError:
                print("debe ingresar valores enteros")    
        busqueda_precio(herramientas, bodega, p_min, p_max)

    elif opcion == 3:
            continuar = "s"
            while continuar == "s":
                codigo = input("Ingrese codigo de herramienta: ").upper()
                while True:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                        if nuevo_precio > 0:
                            break
                        else:
                            print("El precio debe ser mayor que cero")
                    except ValueError:
                        print("Debe ingresar un numero entero")
                resultado = actualizar_precio(bodega, codigo, nuevo_precio)
                if resultado == True:
                    print("Precio actualizado correctamente")
                continuar = input("desea actualizar otro precio (s/n)? ").lower()
                while continuar not in ["s", "n"]:
                    print("Debe ingresar s o n")
                    continuar = input("desea actualizar otro precio (s/n)? ").lower()
    
    elif opcion == 4:
            codigo = input("Ingrese codigo: ").upper()
            nombre = input("Ingrese nombre: ")
            categoria = input("Ingrese categoria: ")
            subcategoria = input("Ingrese subcategoria: ")
            marca = input("Ingrese marca: ")
            pais_origen = input("Ingrese pais de origen: ")
            es_electrica = input("Es electrica? (s/n): ").lower()
            try:
                precio = int(input("Ingrese precio: "))
            except ValueError:
                precio = -1
            try:
                unidades = int(input("Ingrese unidades: "))
            except ValueError:
                unidades = -1
            valido = True
            if not validar_texto(nombre):
                print("El nombre no puede estar vacio")
                valido = False
            if not validar_texto(categoria):
                print("La categoria no puede estar vacia")
                valido = False
            if not validar_texto(subcategoria):
                print("La subcategoria no puede estar vacia")
                valido = False
            if not validar_texto(marca):
                print("La marca no puede estar vacia")
                valido = False
            if not validar_texto(pais_origen):
                print("El pais de origen no puede estar vacio")
                valido = False
            if not validar_es_electrica(es_electrica):
                print("Debe ingresar s o n para herramienta electrica")
                valido = False
            if not validar_precio(precio):
                print("El precio debe ser un entero mayor que cero")
                valido = False
            if not validar_unidades(unidades):
                print("Las unidades deben ser un entero mayor que cero")
                valido = False
            if not validar_texto(codigo):
                print("El codigo no puede estar vacio")
                valido = False
            if valido:
                resultado = agregar_herramienta(
                    herramientas,
                    bodega,
                    codigo,
                    nombre,
                    categoria,
                    subcategoria,
                    marca,
                    pais_origen,
                    es_electrica,
                    precio,
                    unidades
                )
                if resultado == True:
                    print("herramienta agregada")
                else:
                    print("el codigo ya existe")
    
    
    elif opcion == 5:
        codigo = input("Ingrese codigo de herramienta: ").upper()
        resultado = eliminar_herramienta(herramientas, bodega, codigo)
        if resultado == True:
            print("herramienta eliminada")
        else:
            print("el codigo no existe")

    elif opcion=="6":
        print("Programa finalizado")
        
