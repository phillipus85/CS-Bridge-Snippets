"""
RESUMEN: Generador de poemas tipo haiku
Basado en "Beat peatry",
 - URL: https://blog.trinket.io/writing-poetry-in-python/
y en "Haiku Generator in Python"
 - URL: https://www.101computing.net/haiku-generator-in-python/
"""

# dependencias para el generador
from random import choice
from random import randint
import sys

# lista de adjetivos para el poema
adjetivos = [
    "borrascoso", "caluroso", "frio",
    "nublado", "lluvioso", "soleado",
    "amarillo", "azul", "verde",
    "gris", "blanco", "rojo",
    "negro", "emocionante", "productivo",
    "ingenioso", "interesante", "creativo",
    "elegante", "delicado", "complicado",
    "caótico", "ordenado", "divertido",
    "imperfecto", "curioso", "burlón",
    "entrometido", "disruptivo",
    ]

# lista de sustantivos para el poema
sustantivos = [
    "compañero", "Depto. de Sistemas", "oficina",
    "ML", "laboratorio", "Uniandes",
    "escritorio", "computador", "interfaz",
    "consola de comandos", "teclado", "pantalla",
    "balón", "cafe", "ventana",
    ]

# lista de temas intangibles para el poema
intangibles = [
    "investigación", "sistema", "conciencia",
    "creatividad", "diagrama", "programa",
    "pixel", "código", "documentación",
    "proceso", "arquitectura", "software",
    "inteligencia artificial", "formato",
    "experimento", "artículo",
    ]

# lista de temas sobre naturaleza para el poema
naturaleza = [
    "cielo", "estrella",  "atardecer",
    "lluvia", "sol", "nube",
    "luna", "aire", "planta",
    "viento", "montaña", "calor",
    "arbol", "bosque", "Monserrate",
    ]

# lista de verbos para el poema
verbos = [
    "trabajar", "leer", "escribir",
    "dibujar", "programar", "diseñar",
    "organizar", "planear", "editar",
    "escapar", "dormir", "descansar",
    "comer", "molestar"
    ]

# lista de tiempos del dia para el poema
tiempos = [
    "mañana", "tarde", "noche",
    "día", "mes", "semana",
    "semestre", "mediodía",
    ]

# lista de estados para el poema
estados = [
    "feliz", "concentrado", "distraído",
    "cansando", "entretenido", "aburrido",
    "alegre", "emocionado", "creativo", "calmado",
    "estresado", "fascinado", "desconcertado",
    ]

# lista de contenidos para el poema
conectores = [
    "y", "pero", "si",
    "de", "entonces", "así",
    "luego", "mientras", "en",
    "para", "por", "a",
    "tal vez", "tal"
    ]


def elegir_palabra(palabras):
    """elegir_palabra escoje una palabra de una lista de palabras

    Args:
        palabras (list:str): lista de palabras a seleccionar

    Returns:
        str: palabra seleccionada
    """

    return palabras[randint(0, len(palabras) - 1)]


def escribir_haiku():
    """escribir_haiku esccribe un haiku segun las listas de palabras y las
    reglas de la poesia haiku 5-7-5

    Args:
        *args (list): listado variable de listas de palabras

    Returns:
        str: haiku generado
    """
    # escribir primer verso del haiku 5 silabas
    haiku = str()
    verso_1 = escribir_verso(adjetivos,
                             sustantivos,
                             conectores,
                             intangibles,
                             adjetivos)

    haiku = verso_1 + "\n"
    # escribir segundo verso del haiku 7 silabas
    verso_2 = escribir_verso(naturaleza,
                             adjetivos,
                             verbos,
                             estados,
                             conectores,
                             tiempos,
                             adjetivos)

    haiku = haiku + verso_2 + "\n"
    # escribir tercer verso del haiku 5 silabas
    verso_3 = escribir_verso(conectores,
                             sustantivos,
                             adjetivos,
                             verbos,
                             estados)

    haiku = haiku + verso_3 + "\n"
    return haiku


def escribir_verso(*args):
    """escribir_verso escribe un verso segun las listas de palabras

    Args:
        args (list): lista variable de listas de palabras

    Returns:
        str: verso generado
    """
    verso = str()
    for lista in args:
        verso = verso + elegir_palabra(lista) + " "
    return verso


def elegir_titulo(haiku):
    """elegir_titulo filtra las palabras del haiku para elegir el titulo

    Args:
        haiku (str): haiku generado por el programa

    Returns:
        str: titulo del haiku seleccionado
    """
    palabras = haiku.split()
    exclusiones = estados + conectores
    for pal in palabras:
        if pal in exclusiones:
            palabras.pop(palabras.index(pal))

    titulo = "\n" + "="*24 + " Me parece... " + choice(palabras) + " " + "="*24

    return titulo


def imprimir_opciones():
    """imprimir_opciones imprime las opciones del menu

    Returns:
        int: entero con la opcion seleccionada por el usuario
    """

    # print("---------------------------------------------")
    print("------------------- MENU DE OPCIONES ----------------")
    print("\t1. Seleccionar el número de haikus a generar.")
    print("\t2. Generar un haikus.")
    print("\t3. Salir.")
    print("-----------------------------------------------------\n")
    # seleccionar opcion del usuario
    opt_usr = int(input("Seleccione una opción para continuar: "))
    return opt_usr


# variables utiles para el programa
lt_opt_salida = ("s", "S", "1", True, "true", "True", "si", "Si", "SI")

# main del programa
if __name__ == "__main__":

    seguir = True
    max_haiku = 5
    print("++++++++++++++++++++++++++++++++++++++++++++++++++++++")
    print("+++++++++ BIENVENIDO AL GENERADOR DE HAIKUS ++++++++++")
    print("+++++++++   por sa-artea & mp.apolinar10    ++++++++++")
    print("++++++++++++++++++++++++++++++++++++++++++++++++++++++\n")
    while seguir:

        # imprimir opciones del menu
        opt_usr = imprimir_opciones()

        # opciones del menu
        # opción 1: seleccionar el número de haikus a generar
        if opt_usr == 1:
            max_haiku = int(input("Ingrese el número de haikus a generar: "))
            # pokemon_mp = print_load_data(struct_cfg, poke_folder, pokemon_fn)

        # opción 2: generar un haiku
        elif opt_usr == 2:
            # generando los haikus
            for i in range(0, max_haiku):
                haiku = str()
                haiku = escribir_haiku()
                titulo = elegir_titulo(haiku)
                print(titulo)
                print(haiku)

        # finalizar el programa
        else:
            # confirmar salida del programa
            fin_str = "¿desea salir del programa? (s/n): "
            opt_usr = input(fin_str)
            # diferentes opciones de salida
            if opt_usr in lt_opt_salida:
                seguir = False
                print("\nGracias por utilizar el programa.")
        # mensaje de exito de la operacion
        print("¡La operación fue exitosa!\n")
    # fin del programa
    # creditos
    print("\nCreado por sa-artea & mp.apolinar10 @Uniandes")
    sys.exit(0)
# fin del programa
