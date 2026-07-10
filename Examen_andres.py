prendas = {
 'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon',
True],
 'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
 'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester',
True],
 'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
 'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon',
True],
 'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon',
False],
}

bodega = {
 'S001': [7990, 12],
 'S002': [19990, 0],
 'S003': [29990, 3],
 'S004': [24990, 6],
 'S005': [17990, 8],
 'S006': [14990, 2],
}

def mostrar_menu():
    print("========== MENÚ PRINCIPAL =========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")

def leer_opcion():
    opcion_valida = False
    opcion = 0

    while opcion_valida == False:
        try:
            opcion = int(input("Ingrese una opcion: "))

            if opcion >= 1 and opcion <= 6:
                opcion_valida = True
            else:
                print("Opcion ingresada incorrecta")
        except:
            print("Error: opcion invalida")
    
    return opcion

def unidades_categoria(categoria):
    total_unidades = 0

    for codigo in prendas:
        if prendas[codigo][1].lower() == categoria.lower():
            if codigo in bodega:
                total_unidades = total_unidades + bodega[codigo][1]
    
    print(f"El total de unidades disponibles es: {total_unidades}")

def busqueda_precio(p_min, p_max):
    prendas_encontradas = []

    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]

        if precio >= p_min and precio <= p_max and unidades != 0:
            if codigo in prendas:
                nombre = prendas[codigo][0]
                resultado = nombre + codigo
                prendas_encontradas.append(resultado)
    
    return prendas_encontradas

def buscar_codigo(codigo):
    encontrado = False

    for codigo_guardado in bodega:

        if codigo_guardado.lower() == codigo.lower():
            encontrado = True
    
    return encontrado

def actualizar_precio(codigo, nuevo_precio):
    actualizado = False
    if buscar_codigo(codigo, bodega) == True:

        for codigo_guardado in bodega:
            if codigo_guardado.lower() == codigo.lower():
                bodega[codigo_guardado][0] = nuevo_precio
                actualizado = True
    
    return actualizado

#Lo siguiente en la validacion de las variables que ocupe anteriormente

def validar_codigo(codigo):
    if codigo.strip() != "":
        return True
    else:
        return False

def validar_nombre(nombre):
    if nombre.strip() != "":
        return True
    else:
        return False
    
def validar_categoria(categoria):
    if categoria.strip() != "":
        return True
    else:
        return False
    
def validar_talla(talla):
    if talla.strip() != "":
        return True
    else:
        return False
    
def validar_color(color):
    if color.strip() != "":
        return True
    else:
        return False

def validar_material(material):
    if material.strip() != "":
        return True
    else:
        return False
    
def validar_unisex(es_unisex):
    if es_unisex.lower() == "s" or es_unisex.lower() == "n":
        return True
    else:
        return False
    
def validar_precio(precio):
    if precio > 0:
        return True
    else:
        return False
    
def validar_unidades(unidades):
    if unidades >= 0:
        return True
    else:
        return False
    
def agregar_prendas(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, prendas, bodega):
    agregado = False

    if buscar_codigo(codigo, bodega) == False:
        prendas[codigo.upper()] = [
            nombre,
            categoria,
            talla,
            color,
            material,
            es_unisex
        ]

        bodega[codigo.upper()] = [
            precio,
            unidades
        ]
        agregado = True

    return agregado

def eliminar_prenda(codigo, prendas, bodega):
    eliminado = False
    codigo_eliminar = ""

    if buscar_codigo(codigo) == True:
        for codigo_guardado in bodega:
            if codigo_guardado.lower() == codigo.lower():
                codigo_eliminar = codigo_guardado
        
        prendas.pop(codigo_eliminar)
        bodega.pop(codigo_eliminar)

    return eliminado

seguir = True

while seguir == True:
    mostrar_menu()
    opcion = leer_opcion()

    match opcion:
        case 1:
            categoria = input("Ingrese categoria de la prenda: ").strip()

            unidades_categoria(categoria)

        case 2:
            precios_validos = False

            while precios_validos == False:
                try:
                    p_min = int(input("Ingrese precio minimo: "))
                    p_max = int(input("Ingrese precio maximo: "))

                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        precios_validos = True
                    else:
                        print("El precio minimo debe ser menor a precio maximo y no puede ser valor negativo")
                except:
                    print("Error, dato ingresado invalido")
            busqueda_precio(p_min, p_max)
        
        case 3:
            actualizar_otro = True

            while actualizar_otro == True:

                codigo = input("Ingrese codigo de la prenda: ").strip()
                precio_valido = False

                while precio_valido == False:
                    try:
                        nuevo_precio = int("Ingrese nuevo precio del producto: ")

                        if nuevo_precio > 0:
                            precio_valido = True

                        else:
                            print("El precio debe ser mayor a 0")

                    except:
                        print("Error, Dato ingresado incorrecto")

            resultado = actualizar_precio(codigo, nuevo_precio)

            if resultado == True:
                print("Precio actualizado correctamente")
            else:
                print("El codigo ingresado no existe")

            respuesta_valida = False

            while respuesta_valida == False:
                respuesta = input("Desea actualizar otro precio de un producto? (si/no)").strip().lower()

                if respuesta == "si":
                    actualizar_otro = True
                    respuesta_valida = True
                elif respuesta == "no":
                    actualizar_otro = False
                    respuesta_valida = True
                else:
                    print("Ingrese una opcion")
        
        case 4:
            codigo = input("Ingrese codigo de prenda a agregar: ").strip()
            nombre = input("Ingrese nombre de prenda a agregar: ").strip()
            categoria = input("Ingrese categoria de la prenda a agregar: ").strip()
            talla = input("Ingrese talla de prenda: ").strip()
            color = input("Ingrese el color de la prenda: ").strip()
            material = input("Ingrese el material de la prenda: ").strip()
            es_unisex = input("La prenda es unisex? (si/no)").strip().lower()

            datos_numericos_validos = True

            try:
                precio = int(input("Ingrese precio de la prenda: "))
                unidades = int(input("Ingrese cantidad de unidades: "))

            except:
                ("Error: datos agregados invalidos")

            if validar_codigo(codigo) == False:
                print("El codigo no puede estar vacio")
            
            elif validar_nombre(nombre) == False:
                print("No vacío ni solo espacios en blanco")
            elif validar_categoria(categoria) == False:
                print("No vacío ni solo espacios en blanco")
            elif validar_talla(talla) == False:
                print("No vacío ni solo espacios en blanco")
            elif validar_color(color) == False:
                print("No vacío ni solo espacios en blanco")
            elif validar_material(material) == False:
                print("No vacío ni solo espacios en blanco")
            elif validar_unisex(es_unisex) == False:
                print("Debe ingresar una opcion correcta (si o no")

            elif datos_numericos_validos == True:
                if validar_precio(precio) == False:
                    print("El precio a agregar debe ser mayor a 0")
                elif datos_numericos_validos == False:
                    print("Debe ser mayor a 0 o igual a este")
                else:
                    if es_unisex == "si":
                        es_unisex == True
                    else:
                        es_unisex == False
                    
                    resultado = agregar_prendas(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, prendas, bodega)

                    if resultado == True:
                        print("Prenda agregada correctamente")
                    else:
                        print("El codigo ya existe")

        case 5:
            codigo = input("Ingrese codigo de la prenda que desea eliminar: ").strip()

            resultado = eliminar_prenda(codigo, prendas, bodega)
            if resultado == True:
                print("La prenda a sido eliminada correctamente")

            else:
                print("Codigo ingresado no existe")
        
        case 6:
            print("Menu Finalizado")
            seguir = False







