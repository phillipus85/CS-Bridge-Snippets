from stanfordpy.graphics import Canvas as Lienzo
from time import sleep as esperar

ANCHURA_LIENZO = 440
ALTURA_LIENZO = 440

# POSICION INICIAL DEL JUGADOR
POS_X0_JUGADOR = 100
POS_Y0_JUGADOR = 100

# TAMAÑO DEL JUGADOR
LONG_JUGADOR = 30
ALT_JUGADOR = 30
MOVI_JUGADOR = 40

# POSICION INICIAL DE LA META
POS_X0_META = 300
POS_Y0_META = 200

# TAMANHO DE LA META
LONG_META = 40
ALT_META = 40

# TAMANHO DE LOS MURCIELAGOS
LONG_MUR = 20
ALT_MUR = 20

# POSICION INICIAL DE LOS MURCIELAGOS
MAPA_ENEMIGOS =[[45, 210], [45, 370]]

# TAMAÑO DE LOS obstaculos
LONG_OBST = 40
ALT_OBST = 40


def dibujar_cuadrado(lienzo, x1, y1, ancho, alto, relleno, borde):
    # funcion base para dibujar un cuadrado
    dibujo = lienzo.crear_rectangulo(x1,
                                     y1,
                                     x1 + ancho,
                                     y1 + alto,
                                     color = relleno,
                                     contorno = borde)
    return dibujo

def crear_jugador(lienzo, x1, y1, ancho, alto):
    # funcion para dibujar al jugador
    jugador = dibujar_cuadrado(lienzo,
                               x1,
                               y1,
                               ancho,
                               alto,
                               "azulcelesteprofundo",
                               "azulcelesteprofundo")
    return jugador


def crear_meta(lienzo, x1, y1, ancho, alto):
    # funcion de dibujar la meta
    meta = dibujar_cuadrado(lienzo,
                            x1,
                            y1,
                            ancho,
                            alto,
                            "verde",
                            "verde")
    return meta


def crear_obstaculos(lienzo, mapa):
    # funcion para crear obstaculos dentro del lienzo
    obstaculos = []
    fila = 0
    while fila < 11:
        col= 0
        while col < 11:
            celda = mapa[fila][col]
            x1= col * 40
            y1= fila * 40
            if celda == "c":
                pared = dibujar_cuadrado(lienzo, x1, y1, LONG_OBST, ALT_OBST, "morado", "ciruela")
                obstaculos.append(pared)
            col = col + 1
        fila = fila + 1
    return obstaculos


def crear_murcielagos(lienzo, mapa_murcielagos):
    # funcion para crear los murcielagos
    murcielagos = []

    # es lo mismo que la funcion de crear obstaculos pero con dos murcielagos
    for i in range(len(mapa_murcielagos)):
        x = mapa_murcielagos[i][0]
        y = mapa_murcielagos[i][1]
        enemigo = dibujar_cuadrado(lienzo, x, y, LONG_MUR, ALT_MUR, "rojo", "rojo")
        murcielagos.append(enemigo)
    return murcielagos


def detectar_colisiones_murcielagos(lienzo, obstaculos, murcielagos):
    # detencto las colisiones por cada murcielago
    colisiones = []
    for mur in murcielagos:
        cols = detectar_colision(lienzo, obstaculos, mur)
        colisiones.append(cols)
    return colisiones

def mover_murcielagos(lienzo, murcielagos, movimientos):
    for i in range(len(murcielagos)):
        mur = murcielagos[i]
        a, b = movimientos[i]
        if i == 0:
            lienzo.mover(mur, a, b)
            # print("movimientos murcielago", mur, a, b)
           
        else:
            lienzo.mover(mur, a, b)
            # print("movimientos murcielago", mur, a, b)
            

def bloquear_movimiento_murcielagos(lienzo, colisiones, murcielagos, movimientos):
    print("bloquear_movimiento_murcielagos")
    for i in range(len(murcielagos)):
        a, b = movimientos[i]
        mur = murcielagos[i]
        cols = colisiones[i]
        if i == 0:
            bloquear_movimiento(lienzo, cols, mur, a, b)
            # print("bloqueo a", mur, cols, a, b)
            movimientos[i] = a, b

        else:
            bloquear_movimiento(lienzo, cols, mur, a, b)
            # print("bloqueo a", mur, cols, a, b)
            movimientos[i] = a, b


def detectar_colision(lienzo, obstaculos, jugador):
    # funcion general para detectar colisiones, sirve para saber si llega a la meta, puede pasar o si lo mordio un murcielago
    # encontrar la posicion en x, y del jugador
    x1_t = lienzo.obtener_x_izquierda(jugador)
    y1_t = lienzo.obtener_y_superior(jugador)
    # calcular los punto x, y secundarios del jugador
    x2_t = x1_t + LONG_JUGADOR
    y2_t = y1_t + ALT_JUGADOR
    # comprobar lista de colisiones
    colisiones = lienzo.encontrar_superposición(x1_t, y1_t, x2_t, y2_t)
    return colisiones


def bloquear_movimiento(lienzo, colisiones, personaje, dx, dy):
    # por defecto devuelvo el deplazamiento que puedo hacer
    # si hay mas de una figura en el area de superposiciones
    print("colisiones:", colisiones, len(colisiones))
    if len(colisiones) > 1:
        # si me muevo hacia la derecha
        if dx > 0:
            # me devuelvo hacia la izquierda
            lienzo.mover(personaje,  (-1)*dx, 0)
        # si me muevo a la izquierda
        elif dx < 0:
            # me devuelvo a la derecha
            lienzo.mover(personaje, (-1)*dx, 0)
        # si me muevo hacia arriba
        elif dy > 0:
            # me devuelvo hacia abajo
            lienzo.mover(personaje, 0, (-1)*dy)
        # si me muevo hacia abajo
        elif dy < 0:
            # me devuelvo hacia arriba
            lienzo.mover(personaje, 0, (-1)*dy)


def detectar_victoria(lienzo, colisiones, personaje, meta):
    # asumo que no he llegado
    victoria = False
    # detectar con superposicion si el personaje llego a la meta
    if personaje in colisiones and meta in colisiones:
        victoria = True
    return victoria


def detectar_mordida(lienzo, colisiones, personaje, murcielagos):
    # detectar con superposicion si el personaje lo mordio un murcielago
    # asumo que no han mordido
    mordido = False
    for mur in murcielagos:
        if personaje in colisiones and mur in colisiones:
            mordido = True
    return mordido


def main():
    lienzo = Lienzo(ANCHURA_LIENZO, ALTURA_LIENZO)
    lienzo.establecer_color_fondo("negro")

    mapa = [["c","c","c","c","c","c","c","c","c","c","c"],
           ["c","e","e","e","e","e","c","e","e","e","c"],
           ["c","e","c","e","c","e","c","e","c","e","c"],
           ["c","e","c","e","c","e","e","e","c","e","c"],
           ["c","e","c","e","c","c","c","c","c","e","c"],
           ["c","e","e","e","c","e","e","e","e","e","c"],
           ["c","c","c","e","c","e","c","c","c","c","c"],
           ["c","e","e","e","e","e","c","e","e","e","c"],
           ["c","e","c","e","c","c","c","e","c","e","c"],
           ["c","e","e","e","e","e","e","e","e","e","c"],
           ["c","c","c","c","c","c","c","c","c","c","c"]]

    pos_y = [0, 40, 80, 120, 160, 200, 240, 280, 320, 360, 400, 440]
    # crear obstaculos
    obstaculos = crear_obstaculos(lienzo, mapa)

    # crear meta con la funcion
    meta = crear_meta(lienzo, 360, 360, LONG_META, LONG_META)

    # crear personaje
    personaje = crear_jugador(lienzo, 45, 45, LONG_JUGADOR, ALT_JUGADOR)

    # crear enemigos con la funcion crear_murcielagos
    murcielagos = crear_murcielagos(lienzo,MAPA_ENEMIGOS)

    # desplazamiento inicial del jugadore
    desp_x = 0
    desp_y = 0

    # CONDICION DE VICTORIA
    VICTORIA = False

    # CONDICION DE PERDIDA
    MORDIDO = False

    # MOVIMIENTO DE LOS MURCIELAGOS
    MOVI_MURCIELAGOS = [[0, -40], [40, 0]]
    
    primera_tecla = "UNKNOWN_KEY"

    while VICTORIA is not True and MORDIDO is not True:
        teclas = lienzo.obtener_nuevos_clics_teclado()
        print(teclas)
        if len(teclas) > 0:
            primera_tecla = teclas[0]

        # iteraccion del usuario
        if primera_tecla != "UNKNOWN_KEY":
            print(primera_tecla)
            # moverse a la derecha
            if  primera_tecla == "D":
                desp_x, desp_y = MOVI_JUGADOR, 0
            # moverse a la izquierda
            if  primera_tecla == "A":
                desp_x, desp_y = -MOVI_JUGADOR, 0
            # moverse hacia arriba
            if primera_tecla == "W":
                desp_x, desp_y = 0, -MOVI_JUGADOR
            # moverse hacia abajo
            if primera_tecla == "S":
                desp_x, desp_y = 0, MOVI_JUGADOR
            # moviendo el personaje
            lienzo.mover(personaje, desp_x, desp_y)

        # detectar colisiones del jugador con los obstaculos
        colisiones_jugador = detectar_colision(lienzo, obstaculos, personaje)

        # mover los murcielagos
        mover_murcielagos(lienzo, murcielagos, MOVI_MURCIELAGOS)

        # detectar colisiones de los m urcielagos
        colisiones_murcielagos = detectar_colisiones_murcielagos(lienzo,
                                                                 obstaculos,
                                                                 murcielagos)

        # detectar si el personaje lo mordio un murcielago, es decir colision con un murcielago
        MORDIDO = detectar_mordida(lienzo, colisiones_jugador, personaje, murcielagos)

        # detecta si el personaje llego a la meta, es decir hay colision con la meta
        VICTORIA = detectar_victoria(lienzo, colisiones_jugador, personaje, meta)

        # remover la meta de colisiones
        if meta in colisiones_jugador:
            colisiones_jugador.remove(meta)

        # remover los murcielagos de la lista de colisiones
        for m in murcielagos:
            if m in colisiones_jugador:
                colisiones_jugador.remove(m)

        # obstruir movimiento del jugador
        bloquear_movimiento(lienzo,
                            colisiones_jugador,
                            personaje,
                            desp_x,
                            desp_y)
       
        # obstruir movimiendo de los murcielagos
        bloquear_movimiento_murcielagos(lienzo,
                                        colisiones_murcielagos,
                                        murcielagos,
                                        MOVI_MURCIELAGOS)
        # tiempo de esper
        esperar(1/1)
    print("victoria?", VICTORIA)
    print("me mordieron?", MORDIDO)

if __name__ == '__main__':
    main()