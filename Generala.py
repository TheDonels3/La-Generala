#@author: Daniel Dario Dere
#@StartFour-monthPeriod: 11/03/2025
#@devDateSince: 07/05/2025

from random import randint 

"""
Dentro de este Programa se considera que hay Funciones Reutilizables par otros programas:
- Centrar Texto
- Ordenamiento
- InputValidado
- Busqueda Secuencial
""" 

def menu_original(dados, nombres_jugadores, turnos, ciclo_J, ciclo_I):
    """
    ¿Que hace la Funcion?
    Esta funcion se encarga de mostrar por consola el estado visual del juego durante el turno de un jugador en una ronda de Generala.

    Parametros
    - dados (List y Int): Lista original de Dados.
    - nombres_jugadores (List y String): Lista de Nombres de jugadores.
    - turnos (int): Es el numero de turno actual dentro del turno del jugador.
    - ciclo_J (int): Es el indice del jugador actual dentro de la lista.
    - ciclo_I (int): Es el numero de ronda actual, normalmente usado para indicar cuantas veces ya jugo cada jugador.
    """

    print("\n")

    # ─────────────── Mostrar interfaz de Juego (Dados, Rondas, Turnos y Turno de Jugador) ───────────────
    print("╔" + "═" * 55 + "╗")
    print("║            ========== RONDA",ciclo_I+1,"==========" + " " * (len(str(ciclo_I+1))) + "             ║")       
    print("╠" + "═" * 55 + "╣")
    texto = centrar_texto(nombres_jugadores[ciclo_J],39,1)
    print("║Es el turno de: " + texto + "║")
    print("║Turno:", turnos,"                                              ║")
    print("╠" + "═" * 55 + "╣")
    print("║DADOS ACTUALES:                                        ║")
    print("╠" + ("═══╦") * 4 + "═══╗                                   ║")
    print("║ A ║ B ║ C ║ D ║ E ║                                   ║")
    print("╠" + "═══╬" * 4 + "═══╣                                   ║")
    print("║",dados[0],"║",dados[1],"║",dados[2],"║",dados[3],"║",dados[4],"║                                   ║")
    print("╠" + ("═══╩") * 4 + "═══╝                                   ║")


#Centralizacion de Texto
def centrar_texto(texto,ancho_tabla,opcion): 
    """
    ¿Que hace la Funcion?
    Esta funcion se encarga de recibir un texto con un ancho total para ajustarlo a un espacio fijo y se alinea segun la opcion.
    - Opcion 1: Se centrara para la Izquierda
    - Opcion 2: Se centrara para la Derecha
    - Opcion 3: El Texto se centrara al medio

    Creacion de Variables (Dentro de la Funcion):
    - Texto (str): recibera el texto pasado como parametro. Se usa un String para asi tambien valores enteros o flotantes puedan funcionar.
    - Espacios (int): Cantidad de espacios para asignarle a texto. Recibe los parametros ancho_tabla y texto. Va a restar el ancho de tabla -
    el largo del texto
    - Espacios_Izq (int): Cantidad de espacios hacia la izquierda asignados para el texto. Hace la cantidad de espacios y lo divide por 2,
    dando un valor entero (Esto es por -> //).
    - Espacios_Der (int): Cantidad de espacios hacia la derecha asignados para el texto. Resta los espacios menos los espacios a la izquierda
   
    Parametros:
    Texto (str): El que se desea fijar a una medida.
    Ancho_tabla (int): El ancho total de la tabla, que se buscara fijar a una medida.
    Opcion (int): es la opcion que se seleccionara para fijar a una medida.

    Retorna:
    Texto (str): el texto con los espacios asignados segun la opcion indicada.
    """
    
    #Convertimos el contenido de 'texto' a tipo string por si viene con otro tipo de dato
    texto = str(texto)

    #Calculamos cuantos espacios hay que agregar para que el texto se alinee dentro del ancho total de la tabla
    espacios = ancho_tabla - len(texto)   

    #Calculamos cuantos espacios van a la izquierda para centrar el texto 
    espacios_izq = espacios // 2

    #Lo que sobra va a la derecha (por si el numero es impar)
    espacios_der = espacios - espacios_izq

    #Opcion 1: Alinear el texto a la izquierda, rellenando espacios a la derecha
    if (opcion == 1):
        texto = texto + " " * espacios
    #Opcion 2: Alinear el texto a la derecha, agregando espacios a la izquierda
    elif (opcion == 2):
        texto = " " * espacios + texto
    #Opcion 3: Centrar el texto, agregando espacios tanto a la izquierda como a la derecha
    elif (opcion == 3): 
        texto = " " * espacios_izq + texto + " " * espacios_der
    
    return texto


def esperar_tecla():
    """
    ¿Que hace la Funcion?
    Sirve como pausa interactiva en el juego

    Creacion de Variables (Dentro de la Funcion):
    - Tecla (str): Una variable que guarda lo que el usuario escribe cuando el programa le muestra este mensaje
    """

    #Solicita al usuario que presione solo Enter
    tecla = input("║Toque solo Enter para continuar... ")

    #Mientras el usuario ingrese algo (> 0), se repite el mensaje de error
    while len(tecla) != 0:
        tecla = input("║Toque solo Enter para continuar... ")


def inputValidado(texto, opcionIngreso):
    """
    ¿Que hace la Funcion?
    Esta funcion verifica si el texto ingresado por el usuario contiene solo caracteres permitidos, dependiendo del tipo de entrada que se espera

    Creacion de Variables (Dentro de la Funcion): 
    - caracteresNoValidos (str): Es una cadena de caracteres prohibidos, segun lo que se espera que ingrese el usuario.
    - esValido (Booleano): Es una variable booleana (True o False).
    - texto: Es el texto que ingresó el usuario.

    Parametros:
    - opcionIngreso (int): Es un numero que indica el tipo de validación que se va a hacer.

    Retorna:
    - esValido: True cuando el texto NO contiene caracteres prohibidos segun opcionIngreso.
    	        False cuando el texto contiene aunque sea un solo carácter inválido.
    """

    texto = str(texto)
    caracteresNoValidos = ""
    esValido = True

    #Validacion para ingreso numerico (opcionIngreso = 2)
    if (opcionIngreso == 1):

        #Caracteres no validos si se espera un número
        caracteresNoValidos = "abcdefghijklmnñopqrstuvwxyzABCDEFGHIJKLMNÑOPQRSTUVWXYZáéíóúýäëöïüÿûùõòøôÁÉÍÓÚÝÄËÏÖÜÀÂÃ@!#$?¥£¤Å%&/±²³()=<>¾§¼¸½º«¯¿»?®¡!·¶´¹,;.:-_´¨+*{}µ[]|¦°~^`~þ÷îìèçæåãâàÞß×ÛÙØÕÔÒÐðÌÎÈÊÆ\"\\"

    #Validacion para ingreso de texto natural (opcionIngreso = 2)
    elif (opcionIngreso == 2):

        #Caracteres no validos si se espera un texto (nombres, etc.)
        caracteresNoValidos = "0123456789@!#$?¥£¤%&/±²³()=<>¾§¼¸½º«¯¿»?®¡!·¶´¹,;.:-_´¨+*{}µ[]|¦°~^`~þ÷Þß×\"\\"

    #Recorrer cada caracter del valor ingresado
    for i in range(len(texto)):
        for j in range(len(caracteresNoValidos)):
            if (texto[i] == caracteresNoValidos[j]):
                esValido = False
   
    return esValido


#Funcion de la Busqueda Secuencial (Usa para buscar nombres repetidos)
def busqueda_secuencial(lista, valor):
    """
    Esta funcion se encarga de busca un valor indicado atravez de recorrer todos los espacios de la lista 1x1. Si no encuentra el valor, 
    decresera la variable (n -= 1) hasta en encontrarlo retornado un valor mayor o igual a 0 (indice), en caso de no serlo retornara -1.

    Creacion de Variables (Dentro de la Funcion):
    - N (int): Se encarga de guardan el largo de la Lista. Len(lista) - 1 se usa cuando necesitás acceder al índice del último elemento de una lista.

    Parametros:
    - Lista (list y int): Es la lista que se le entregara a la funcion.
    - Valor (int): Es el valor que se le entregara a la funcion.
    
    Retorna:
    - N (int): Retorna -1 (valor no encontrado) o el indice del valor encontrado.

    """

    n = len(lista) - 1 

    while n >= 0 and lista[n] != valor:
            n -= 1

    if  n < 0:
        n = -1

    return n


#Algoritmo de Ordenamiento por Burbuja (Usada para ordenar Lista de Dados)
def ordenamiento(lista):
    """
    ¿Que hace la Funcion?
    ordena una lista de numeros de menor a mayor usando el metodo ordenamiento por Burbuja.

    Parametros:
    - Lista (list y int)

    Retorna:
    - No retorna nada por que en Python las Listas son Objetos Mutables. Se pueden modificar directamente
      dentro de la funcion.
    """
    #Recorre cada elemento de la lista y compara cada par de elementos vecinos.
    for i in range(len(lista)):
        for j in range(len(lista)-1):

            #Si el elemento actual es mayor que el siguiente, los intercambia
            if (lista[j] > lista[j+1]):
                aux = lista[j+1]
                lista[j+1] = lista[j] 
                lista[j] = aux


#Funcion que genera una lista con 5 dados lanzados aleatoriamente
def creacion_dados():
    #Se crea una lista vacia para guardar los valores de los dados
    dados = [] 

    #Se generan 5 valores aleatorios entre 1 y 6, simulando el lanzamiento de 5 dados
    for i in range(5):
        dados.append(randint(1, 6))
    
    return dados


#Funcion del Menu de Reglas
def menu_reglas():
    """
    ¿Que hace la Funcion?
    Muestra un menú interactivo de reglas del juego de Generala.
    Permite al usuario seleccionar entre varias opciones, hasta que elige salir (opción 6).

    Creacion de Variables (Dentro de la Funcion):
    - Ancho (int): Ancho de la interfaz de las reglas.
    - Opcion (str): variable que almacena la opción ingresada por el usuario.
    - Texto (str): cadena que contiene el título del menú, luego centrada según el ancho definido.
    """

    #Variables Definidas
    ancho = 45
    opcion = ""
    texto = "=== MENÚ DE REGLAS DE GENERALÁ ==="
    texto = centrar_texto(texto, ancho,3)

    # ─────────────── Mostrar menu de reglas ───────────────
    #Bucle principal del menú de reglas, se repite hasta que el usuario elige la opcion "6"
    while (opcion != "6"):
        
        #Imprime el encabezado del menu
        print()
        print("╔" + "═" * ancho + "╗")
        print("║"+ texto +"║")
        print("╠" + ancho * "═" + "╣")

        #Opciones del menu de reglas
        print("║1. ¿Qué es la Generala?                      ║")
        print("║2. ¿Cómo se juega?                           ║")
        print("║3. Combinaciones y puntajes                  ║")
        print("║4. ¿Cómo se gana?                            ║")  
        print("║5. Opciones de jugada                        ║")  
        print("║6. Volver al menú principal                  ║")
        print("╠" + ancho * "═" + "╣")
        print("║Elegí una opción (1-6)                       ║")

        #Se recibe la opcion elegida por el usuario
        opcion = (input("╠═►"))
        print("╠" + ancho * "═" + "╣")

        #Opcion 1: Explicación del juego
        if (opcion == "1"):
            print("║- 🎲 La Generala es un juego de dados donde  ║\n║  cada jugador intenta obtener combinaciones ║\n║  con 5 dados para sumar puntos.             ║")

        #Opcion 2: Explica el funcionamiento de los turnos y las tiradas
        elif (opcion == "2"):
            print("║- 🧑‍🤝‍🧑 Cada jugador juega por turnos.      ║\n║- 🎲 En cada turno se tiran 5 dados, Max.3.  ║\n║- ✔️ En cada tirada podés guardar algunos     ║\n║  dados y volver a tirar los demás.          ║\n║- 📋 Al final del turno, anotás una          ║\n║  combinación en tu hoja de puntos.          ║")

        #Opcion 3: Detalla todas las combinaciones posibles y sus puntajes
        elif (opcion == "3"):
            print("║📝 Combinaciones posibles:                   ║\n║- 1 al 6: Sumar dados del número elegido.    ║\n║- Escalera: 1-2-3-4-5 o 2-3-4-5-6 (25 pts)   ║\n║- Full: 3 de un número + 2 de otro (35 pts)  ║\n║- Poker: 4 iguales (45 pts)                  ║\n║- Generala: 5 iguales (50 pts)               ║\n║- Doble Generala: 2da Generala → Insta. Win🏆║\n║- 5 pts extra si sale una combinacion a la   ║\n║  primera tirada.                            ║")
        
        #Opcion 4: Describe cómo se determina al ganador
        elif (opcion == "4"):
            print("║- 🏆 Gana quien tiene más puntos al completar║\n║  todas las combinaciones.                   ║")

        #Opcion 5: Explica las acciones posibles durante una jugada
        elif (opcion == "5"):
            print("║ 1) Sumar Puntos:                            ║\n║ - Selecciona esta opcion para agregar los   ║\n║   puntos obtenidos en la combinacion que    ║\n║   has logrado.                              ║")
            print("║ 2) Descartar Dados:                         ║\n║ - Elige la opcion para descartar dados y    ║\n║   tirar de nuevo.                           ║")
            print("║ 3) Eliminacion de Combinacin:               ║\n║ - Usa esta opcion para borrar una           ║\n║   combinacion que ya no quieras usar        ║")
        
        #Opcion 6: Sale del menu de reglas y vuelve al principal
        elif (opcion == "6"):
            print("║Volviendo al menú principal...               ║")
            print("╚" + ancho * "═" + "╝")
            print() 
        
        #Si se ingresa una opcion inválida
        else:
            print("║- Opción inválida. Por favor, elegí una      ║\n║  opción del 1 al 5.                         ║")

        #Cierre de seccion y pausa para que el usuario pueda leer
        if opcion != "6":
            print("╠" + ancho * "═" + "╣")
            esperar_tecla()
            print("╚" + ancho * "═" + "╝")


#Funcion de Ingreso de Informacion
def ingreso_jugadores():
    """
    ¿Que hace la Funcion?
    Solicita al usuario la cantidad de jugadores y sus nombres.
    Valida que la cantidad sea entre 2 y 6, y que los nombres sean válidos y únicos.

    Creacion de Variables (Dentro de la Funcion):
    - nombres_jugadores (list y str): Es una lista vacia que se usa para guardar los nombres validos de los jugadores que se van ingresando.
    - cantidad_jugadores (str y int): Es una variable que guarda la cantidad de jugadores que ingresó el usuario.
      es un texto (string) al inicio porque viene de input(), pero luego se convierte a entero para usarlo en bucles y validaciones.
    - esValido (Booleano): Variable booleana (True o False) que indica si el dato ingresado cumple las reglas de validacion
    - nombre_ingresado (str): Es la cadena de texto que ingresa el usuario como nombre para cada jugador durante el ciclo.
    - valor: Guarda el resultado de la funcion busqueda_secuencial, verifica si el nombre no es repetido.

    Retorna:
    - nombres_jugadores (list y str)
    """

    nombres_jugadores = []

    # ─────────────── Mostrar menu de incio de generala ───────────────
    #Encabezado del menu de bienvenida
    print("╔" + 55 * "═" + "╗")
    print("║        ==== BIENVENIDO A GENERALA CLÁSICA ====        ║")
    print("╠" + 55 * "═" + "╣")
    print("║ Ingrese la cantidad de jugadores. (Min: 2 / Max: 6)   ║")

    #Ingreso de Cantidad de Jugadores y Validacion de la cantidad de jugadore4s
    cantidad_jugadores = (input("╠═►"))
    esValido = inputValidado(cantidad_jugadores, 1)
    
    #Repite el ingreso hasta que la cantidad sea valida (entre 2 y 6)
    while ((esValido != True) or (len(cantidad_jugadores) == 0) or (int(cantidad_jugadores) < 2) or (int(cantidad_jugadores) > 6)):
        print("╠" + "═" * 55 + "╣")
        print("║ ERROR: Solo se puedo entre Min: 2 / Max: 6 jugadores  ║")
        print("║ Reingrese la cantidad de jugadores                    ║")
        print("╠" + "═" * 55 + "╣")
        cantidad_jugadores = (input("╠═►"))
        esValido = inputValidado(cantidad_jugadores, 1)

    #Muestra mensaje para comenzar a ingresar los nombres de los jugadores
    print("╠" + 55 * "═" + "╣")
    print("║       ==== INGRESO DE NOMBRES DE JUGADORES ====       ║")
    print("╠" + 55 * "═" + "╣")

    #Ciclo para ingresar y validar el nombre de cada jugador
    for i in range(int(cantidad_jugadores)):
        esValido = False
        print("║ Jugador",i+1,"→ Ingrese su nombre                         ║")
        nombre_ingresado = input("╠═►")
        esValido = inputValidado(nombre_ingresado,2)
        valor = busqueda_secuencial(nombres_jugadores,nombre_ingresado)

        #Valida que el nombre no contenga caracteres invalidos, no este repetido, y tenga longitud correcta
        while (esValido != True) or (valor != -1) or ((len(nombre_ingresado) < 1) or (len(nombre_ingresado) > 13)):
            print("╠" + 55 * "═" + "╣")
            print("║ ERROR:                                                ║\n║ - No se permiten números, símbolos ni espacios        ║\n║ - O ya se encuentra ingresado el nombre registrado    ║\n║ - Solo se permiten Min: 1 / Max: 13 caracteres        ║")
            print("╠" + 55 * "═" + "╣")
            print("║ Jugador",i+1,"→ Reingrese su nombre                       ║")
            nombre_ingresado = input("╠═►")   
            esValido = inputValidado(nombre_ingresado,2)
            valor = busqueda_secuencial(nombres_jugadores,nombre_ingresado)

        #Guarda el nombre valido en la lista
        nombres_jugadores.append(nombre_ingresado)

    print("╚" + 55 * "═" + "╝")

    return nombres_jugadores


#Sistema de detección de Full
def es_Full(dados):
    """
    ¿Que hace la Funcion?
    determina si una lista de 5 dados representa un "Full" en Generala.
    El Full se forma con una combinacion de 3 dados de un mismo valor y 2 dados de otro

    Creacion de Variables (dentro de la funcion):
    - cont_1 Y cont_2 (int): que guardan cuantas veces aparece cada uno de los dos valores diferentes en la lista de dados.
    - num1 (int): El primer numero tomado como referencia (el valor del primer dado).
    - num2 (int): El segundo numero de referencia, que es distinto de num1 y se busca dentro de los dados.
    - esFull (Booleana): Variable booleana que indica si la combinacion es un Full (True) o no (False).

    Parametros:
    - Dados (list y int): lista de 5 numeros enteros

    Retorna:
    - esFull
    """

    #Variables para contar repeticiones
    cont_1 = 0
    cont_2 = 0
    num1 = dados[0] #Primer Numero de Referencia
    num2 = 0 #Segundo Numero de referenia (distinto de num1)
    esFull = False 
    
    #Buscar un Numero diferente al primero
    for i in range(1, len(dados)):
        if (dados[i] != num1):
            num2 = dados[i] 
    
    #Cuantas veces aparece cada uno de los dos numeros
    for i in range(len(dados)):   
        if (dados[i] == num1):  
            cont_1 += 1 
        elif (dados[i] == num2):
            cont_2 += 1
    
    #Verifica si hay una combinación de 3 + 2 (o 2 + 3) → Full válido
    if ((cont_1 == 3 and cont_2 == 2) or (cont_1 == 2 and cont_2 == 3)):
        esFull = True

    return esFull


#Sistema de Deteccion de Poker.
def es_Poker(dados): 
    """
    ¿Que hace la Funcion?
    determina si una lista de 5 dados representa un "Poker" en Generala.
    Un Poker se forma con 4 dados del mismo numero y 1 dado diferente

    Creacion de Variables (Dentro del Funcion):
    - esPoker (Booleana): Variable booleana que indica si es Poker (True) o no (False).
    - Las otras variables iguales a la funcion Full.

    Parametros:
    - El mismo que Full

    Retorna:
    - esPoker
    """

    #Variables de conteo para dos números diferentes
    cont_1 = 0
    cont_2 = 0
    num1 = dados[0]  #Primer numero de referencia
    num2 = 0  #Segundo numero distinto
    esPoker = False

    #Bucar un segundo numero distinto al primero
    for i in range(1, len(dados)):
        if (dados[i] != num1):
            num2 = dados[i]

    #Contar cuantas veces aparece cada numero
    for i in range(len(dados)):   
        if (dados[i] == num1):  
            cont_1 += 1 
        elif (dados[i] == num2):
            cont_2 += 1

    #Verificar si hay 4 de un numero y 1 de otro -> Poker Valido
    if ((cont_1 == 4 and cont_2 == 1) or (cont_1 == 1 and cont_2 == 4)):
        esPoker = True

    return esPoker

 
#Sistema de Deteccion de Generala.
def es_Generala(dados): 
    """
    ¿Que hace la Funcion?
    Verifica si los 5 dados tienen el mismo valor
    Una Generala se forma cuando los 5 dados muestran el mismo numero. 

    Creacion de Variables (Dentro de la funcion):
    - Cont (int): Contador que cuenta cuantos dados tienen el mismo valor que el primer dado.
    - esGenerala (Booleana): Variable booleana que indica si es Generala (True) o no (False).

    Parametros:
    - El mismo que Full y Poker.

    Retorna:
    - esGenerala
    """

    cont = 0           
    esGenerala = False  
    
    #Recorre todo los dados y cuenta cuantos coinciden con el primero
    for i in range(len(dados)):   
        if (dados[0] == dados[i]):  
            cont += 1 

    #Si los 5 dados son iguales -> Generala
    if ((cont == 5)):
        esGenerala = True

    return esGenerala


#Sistema de Deteccion de Escalera
def es_Escalera(dados):
    """
    ¿Que hace la funcion?
    Verifica si la lista de dados forma una escalera válida en Generala.
    Una Escalera valida puede ser 1-2-3-4-5 o 2-3-4-5-6

    Creacion de Variables (Dentro de la funcion):
    - esEscalera: Variable booleana que indica si los dados forman una Escalera (True) o no (False).

    Parametros:
    - Dados (list y int): Se le entrega una lista ordenada de Dados

    Retorna:
    - esEscalera
    """

    esEscalera = False
    
    #Verifica los dados para que formen una escalera valida
    if ((dados == [1,2,3,4,5]) or (dados == [2,3,4,5,6])):
        esEscalera = True

    return esEscalera


#Funcion para la Suma de los Dados
def sumada_dados(dados, jugadores_info, ciclo_J):
    """
    ¿Que hace la funcion?
    Esta funcion muestra al jugador las opciones disponibles para sumar puntos segun los dados que tiene, valida la opcion del jugador 
    y actualiza la puntuacion en la opcion seleccionada. Tambien permite al jugador cancelar la acción y regresar al menu anterior. 
    y retorna la opcion elegida o -1 si decide no sumar puntos.

    Creacion de Variables (Dentro de la funcion):
    - puntuacion (list y int): Lista que almacenara la suma de los dados para cada numero del 1 al 6.
    - puntos (int): Variable temporal para sumar el valor de los dados iguales (del 1 al 6).
    - suma_dados (str y int): Variable que recibe la opcion elegida por el jugador para sumar en la casilla correspondiente.
    - esValido (Booleano): Variable booleana que indica si la entrada del usuario es valida, con la funcion inputValidado.
    - tiene_casillas_libres (Boleano): Indica si en la Matriz quedan Casillas Libres para sumar puntos (Del 1 al 6)
    - puede_sumar (Boleano): Indica si en la casilla que quiere sumar se puede.
    
    Parametros:
    - dados (list y int): lista de 5 numeros enteros
    - jugadores_info (matriz y int): matriz que contiene la informacion de puntuaciones de cada jugador.
    - ciclo_J (int): indice del jugador actual en la lista 

    Retorna:
    - suma_dados
    """
    puntuacion = [] 
    puede_sumar = False
    tiene_casillas_libres = False
    esValido = False

    # ─────────────── Mostrar menu de sumas posibles ───────────────
    #Se recorren los numeros del 1 al 6 para calcular la suma de los dados que coinciden con cada numero.
    #Solo se muestran las opciones disponibles (casillas aun no utilizadas y no posean valores <= 0).
    print("╠" + 55 * "═" + "╣")
    for i in range(1, 7):
        puntos = 0
        for j in range(len(dados)):
            if (dados[j] == i):
                puntos += dados[j]
        puntuacion.append(puntos)  
        texto = centrar_texto(puntos,2,1)
        
        if jugadores_info[ciclo_J][i-1] == 0:
            tiene_casillas_libres = True  
            if puntos > 0:
                puede_sumar = True  
                print("║" + str(i) + ") " + "Numero " + str(i) + ": " + texto + " pts                                    ║")

    #Se verifica si el jugador todavia tiene alguna casilla de 1 a 6 disponible y que sume puntos
    for i in range(6):
          if jugadores_info[ciclo_J][i] == 0 and puntuacion[i] > 0:
            puede_sumar = True

    #No hay ninguna casilla del 1 al 6 disponible
    if tiene_casillas_libres == False:
        print("║Ya no puedes sumar dados. Todas las casillas estan     ║\n║llenas y no disponibles                                ║")
        print("║(Ingresá -1 para volver al menu anterior)              ║")
        suma_dados = (input("╠═►"))  

    #Hay casillas libres, pero ninguna suma puntos con los dados actuales
    if puede_sumar == False:
        print("║No tienes dados que sumen puntos en las casillas libres║")
        print("║(Ingresá -1 para volver al menu anterior)              ║")
        suma_dados = (input("╠═►"))  

    #Se le pide al jugador que elija un número del 1 al 6, o que vuelva con -1
    if puede_sumar == True:
        print("║¿A qué numero del 1 al 6 queres sumar tus dados?       ║")
        print("║(Ingresa -1 para volver al menu anterior)              ║")
        suma_dados = (input("╠═►"))  
        esValido = inputValidado(suma_dados,1)
    
    #Mientras la entrada no sea "-1" y sea inválida (caracteres, fuera de rango, o casilla ocupada), se sigue pidiendo
    while (suma_dados != "-1") and (
        (esValido != True) 
        or (len(suma_dados) == 0) 
        or (int(suma_dados) < 1) 
        or (int(suma_dados) > len(puntuacion)) 
        or (jugadores_info[ciclo_J][int(suma_dados) -1] != 0)
        or (puntuacion[int(suma_dados) - 1] == 0)):
            
            print("╠" + "═" * 55 + "╣")      
            print("║ERROR:                                                 ║\n║ - No se Permiten Caracteres                           ║\n║ - Numero Fuera de Rango (Del 1 al 6)                  ║\n║ - Ya posee Puntos en esa Casilla                      ║\n║ - No podés sumar a un número con 0 puntos             ║")
            print("╠" + "═" * 55 + "╣")      
            print("║¿A qué numero del 1 al 6 queres sumar tus dados?       ║")
            print("║(Ingresa -1 para volver al menu anterior)              ║")
            suma_dados = (input("╠═►")) 
            esValido = inputValidado(suma_dados,1)

    #Si el jugador eligió una opción válida (distinta de -1), se actualiza la puntuación
    if suma_dados != "-1":
        suma_dados = int(suma_dados) - 1
        jugadores_info[ciclo_J][suma_dados] = puntuacion[suma_dados]

    print("╚" + 55 * "═" + "╝")

    return suma_dados


#Funcion para Descargar Dados 
def descarte_dados(dados):
    """
    ¿Que hace la funcion?
    Esta funcion permite al jugador elegir cuantos dados quiere volver a tirar (de 1 a 5), y cuáles dados especificos desea 
    descartar para lanzar nuevamente. Valida la cantidad y la elección de dados, evita que el jugador repita descartes y 
    le da la opcion de cancelar la accion. Finalmente, actualiza la lista original de dados con los nuevos valores lanzados y 
    devuelve la cantidad de dados que se tiraron de nuevo o "-1" si el jugador cancelo.
    
    Creacion de Variables (Dentro de la funcion):
    - dados_temporales (list y int): Copia de la lista original.
    - descartes_repetidos (list y int):Lista que guarda qué dados (identificados por letras 'a' a 'e') ya fueron descartados para evitar que el jugador los repita.
    - dados_tirados (int): Contador de cuantos dados se han vuelto a tirar en la ronda actual.
    - dado_descartado (int): Variable temporal para almacenar la letra del dado que el jugador quiere volver a tirar.
    - cantidad (str): Representa cuantos dados el jugador desea volver a tirar o "-1" para cancelar.    
    - esValido: Variable booleana que indica si la entrada del jugador es válida segun la funcion inputValidado.

    Retorna:
    - cantidad
    """
    dados_temporales = copy_dados(dados)
    descartes_repetidos = []
    dados_tirados = 0
    dado_descartado = 0 

    # ─────────────── Mostrar menu de descarte de dados ───────────────
    #Solicita al usuario cuantos dados quiere volver a tirar
    print("╠" + "═" * 55 + "╣")
    print("║¿Cuántos dados queres volver a tirar? (Min: 1 / Max: 5)║")
    print("║(Ingresá -1 para volver al menú anterior)              ║")
    cantidad = (input("╠═►"))

    #Validación basica de entrada
    esValido = inputValidado(cantidad,1)
    print("╠" + "═" * 55 + "╣")  
    
    #Si la entrada es invalida, se repite hasta que sea valida o el usuario cancele
    while (cantidad != "-1") and (
        (esValido != True) or 
        (len(cantidad) == 0) or 
        (int(cantidad) < 1) or 
        (int(cantidad) > 5)):
        
        print("║ERROR:                                                 ║\n║ - No se Permiten Caracteres                           ║\n║ - Numero Fuera de Rango (Del 1 al 6)                  ║")
        print("╠" + "═" * 55 + "╣")   
        print("║Reingrese la cantidad de Dados (Min: 1 / Max: 5)       ║")
        print("║(Ingresá -1 para volver al menú anterior)              ║")
        cantidad = (input("╠═►"))
        esValido = inputValidado(cantidad,1)
        print("╠" + "═" * 55 + "╣")  

    #Si el usuario elige tirar los 5 dados, se reemplazan todos automáticamente
    if (cantidad == "5"):   
        for i in range(len(dados)):
            dados_temporales[i] = randint(1, 6)

    #Si el usuario elige tirar menos de 5 dados, se pregunta individualmente cuales  
    else:
        #Descarte de Dados
        while (dados_tirados < int(cantidad)):
            print("║¿Qué dado querés tirar de nuevo? (A a E)               ║")
            print("║(Ingresá -1 para volver al menú anterior)              ║")
            dado_descartado = (input("╠═►")).lower()
            
            #Verifica si ese dado ya fue descartado previamente
            valor = busqueda_secuencial(descartes_repetidos, dado_descartado)

            #Si el dado ya fue descartado, se vuelve a pedir otro
            while valor != -1:
                print("╠" + "═" * 55 + "╣")   
                print("║ERROR: El Valor ya fue Descartado                      ║")
                print("╠" + "═" * 55 + "╣")   
                print("║¿Qué dado querés tirar de nuevo? (A a E)               ║")
                print("║(Ingresá -1 para volver al menú anterior)              ║")
                dado_descartado = (input("╠═►")).lower()
                valor = busqueda_secuencial(descartes_repetidos, dado_descartado)
                print("╠" + "═" * 55 + "╣")   
            
            #Si el usuario ingresa -1, se cancela el proceso
            if (dado_descartado == "-1"):
                    cantidad = "-1"

            #Segun la letra ingresada, se reemplaza el dado correspondiente por uno nuevo
            if (dado_descartado == "a"):
                    dados_temporales[0] = randint(1, 6)
                    descartes_repetidos.append(dado_descartado)
                    dados_tirados += 1
            elif (dado_descartado == "b"):
                    dados_temporales[1] = randint(1, 6)
                    descartes_repetidos.append(dado_descartado)
                    dados_tirados += 1
            elif (dado_descartado == "c"):
                    dados_temporales[2] = randint(1, 6)
                    descartes_repetidos.append(dado_descartado)
                    dados_tirados += 1
            elif (dado_descartado == "d"):
                    dados_temporales[3] = randint(1, 6)
                    descartes_repetidos.append(dado_descartado)
                    dados_tirados += 1
            elif (dado_descartado == "e"):
                    dados_temporales[4] = randint(1, 6)
                    descartes_repetidos.append(dado_descartado)
                    dados_tirados += 1

            else:
                print("╠" + "═" * 55 + "╣")   
                print("║Caracter Invalido. Usá A, B, C, D o E.                 ║")
                print("╠" + "═" * 55 + "╣")   
            
    #Solo se actualizan los dados originales si no se cancelo el descarte
    if dado_descartado != "-1":
        for i in range(5):
            dados[i] = dados_temporales[i]

    print("╚" + 55 * "═" + "╝")

    #Se devuelve la cantidad (o "-1" si el usuario canceló)
    return cantidad

#Funcion encargada de Eliminar las Combinaciones
def eliminacion_combinaciones(jugadores_info, ciclo_J, combinaciones):
    """
    ¿Que hace la funcion?
    Esta funcion muestra un menu para que el jugador pueda eliminar alguna combinacion de su hoja de puntuacion que todavia 
    no tiene puntos asignados (es decir, casillas con valor 0).

    Creacion de Variables (Dentro de la funcion):
    - confirmacion: Guarda la respuesta del jugador para confirmar o cancelar la eliminacion ("s" o "n").
    - opcion: Numero (en string) que representa la combinacion que el jugador quiere eliminar, o "-1" para cancelar.
    - esValido: Variable booleana que indica si la entrada del jugador es valida segun la funcion inputValidado.
    
    Parametros:
    - jugadores_info (matriz y int): matriz que contiene la informacion de puntuaciones de cada jugador.
    - ciclo_J (int): indice del jugador actual en la lista 
    - combinaciones (list y str): Lista con los nombres de las combinaciones

    Retorna
    - opcion
    """
    confirmacion = ""

    # ─────────────── Mostrar menu de eliminacion de combinaciones ───────────────
    #Interfaz para mostrar combinaciones disponibles para eliminar
    print("╠" + "═" * 55 + "╣")      
    print("║Combinaciones disponibles para eliminar:               ║")
    for i in range(len(jugadores_info[ciclo_J]) - 1):
        texto = centrar_texto(combinaciones[i], 49, 1)

        #Muestra combinaciones con valor 0 (no usadas, disponibles para eliminar)
        if (jugadores_info[ciclo_J][i] != "---" and jugadores_info[ciclo_J][i] == 0 and i <= 8):
            print("║" + str(i+1) + ") " + texto,"  ║")
        elif (jugadores_info[ciclo_J][i] != "---" and jugadores_info[ciclo_J][i] == 0):
            print("║" + str(i+1) + ") " + texto," ║")
    
    #Solicita al usuario qué combinación desea eliminar
    print("║Ingresa el Numero de Combinación que queres Eliminar   ║")
    opcion = (input("╠═►"))
    esValido = inputValidado(opcion,1)

    while opcion != "-1" and confirmacion != "s":

       #Validación de entrada: rango válido, número, o que no este eliminado
        while (opcion != "-1") and (
            (esValido != True) 
            or (len(opcion) == 0) 
            or (int(opcion) < 1) 
            or (int(opcion) > len(jugadores_info[ciclo_J]) - 1) 
            or (jugadores_info[ciclo_J][int(opcion) -1] != 0)):

            print("╠" + "═" * 55 + "╣")      
            print("║ERROR:                                                 ║\n║ - No se Permiten Caracteres                           ║\n║ - Numero Fuera de Rango (Del 1 al 11)                 ║\n║ - Ya posee un valor la Combinacion                    ║\n║ - Ya se encuentra Eliminada la Combinacion            ║")
            print("╠" + "═" * 55 + "╣")      
            print("║Ingresa el Numero de Combinacion que queres Eliminar   ║")
            opcion = (input("╠═►")) 
            esValido = inputValidado(opcion, 1)
            
    #Confirmación del usuario antes de eliminar
        print("║¿Estás seguro de eliminar " + combinaciones[int(opcion) - 1] + "? (s/n)              ")
        confirmacion = (input("╠═►")).lower()

        #Si confirma, se elimina la combinacion (se marca con '---')
        if (confirmacion == "s"):
            jugadores_info[ciclo_J][int(opcion) - 1] = "---"
            print("╠" + "═" * 55 + "╣")
            print("║Combinación eliminada con exito.                       ║")
            print("╚" + 55 * "═" + "╝")
    
        #Si cancela, se informa y se termina
        elif (confirmacion == "n"):
            print("╠" + "═" * 55 + "╣")
            print("║Eliminación cancelada.                                 ║")
            print("╚" + 55 * "═" + "╝")
            opcion = "-1"
        
        #Si la respuesta no es 's' ni 'n', se vuelve a preguntar
        else:
            print("╠" + "═" * 55 + "╣")  
            print("║Opcion Invalida. Elija s/n                             ║")
            print("╠" + "═" * 55 + "╣")  
            print("║¿Estás seguro de eliminar " + combinaciones[int(opcion) - 1] + "? (s/n)              ")
            confirmacion = (input("╠═►")).lower()

    return opcion

 
#Interfaz de Menu con Descartes
def mostrar_menu_con_descartes(cant_descartes):
    print("║Cantidad de Descartes ->", cant_descartes, "                            ║")
    print("╠" + "═" * 55 + "╣")
    print("║¿Qué quieres hacer con tus dados?                      ║")
    print("║1) Sumar puntos                                        ║")
    print("║2) Descartar dados                                     ║")
    print("║3) Eliminar una combinacion                            ║")

    return cant_descartes

def mostrar_menu_sin_descartes(cant_descartes):
    print("║Cantidad de Descartes ->", cant_descartes, "                            ║")
    print("╠" + "═" * 55 + "╣")
    print("║1) Descartar dados                                     ║")
    print("║2) Eliminar una combinación                            ║")

    return cant_descartes

#Interfaz de Menu sin Descartes
def mostrar_menu_sin_descartes():
    print("║No posees mas descartes.                               ║")
    print("╠" + "═" * 55 + "╣")
    print("║1) Sumar puntos                                        ║")
    print("║2) Eliminar una combinación                            ║")


def flujoDelJuego(dados, turnos, nombres_jugadores, jugadores_info,ciclo_I, ciclo_J, combinaciones, dados_copias):
    """
    ¿Que hace la funcion?
    Esta funcion controla el flujo principal del turno de un jugador en el juego.

    Creacion de Variables (Dentro de la Funcion):
    - cant_descartes (int): Cantidad de descartes que posee el jugador por su turno
    - esValido (booleano): Variable booleana que indica si la entrada del jugador es valida segun la funcion inputValidado.
    - opcion (int): la opcion ingresada por el jugador

    Parametros:
    - dados (list y int): lista de 5 numeros enteros
    - turnos (int): Contador que indica cuántas tiradas 
    - nombres_jugadores (List y String): Lista de Nombres de jugadores.:
    - jugadores_info (matriz y int): matriz que contiene la informacion de puntuaciones de cada jugador.
    - ciclo_I (int): Es el numero de ronda actual, normalmente usado para indicar cuantas veces ya jugo cada jugador.:
    - ciclo_J (int): indice del jugador actual en la lista 
    - combinaciones (list y str): Lista con los nombres de las combinaciones
    - dados_copias (List y int): Copia de la lista original de Dados
    - esValido: Variable booleana que indica si la entrada del jugador es valida segun la funcion inputValidado

    Retorna:
    - turnos 
    """

    esValido = False
    cant_descartes = 2
    
    #Ciclo principal que se ejecuta hasta que se complete un turno valido
    while (esValido != True):
        
        #Ciclo para controlar los turnos del jugador (máximo 3 turnos)
        while (turnos < 4):

            #Mostrar menú original con estado actual (dados, jugador, turnos)
            menu_original(dados, nombres_jugadores, turnos, ciclo_J, ciclo_I)

            #Detectar combinaciones validas y actualizar contador de turnos
            turnos = deteccion_combinaciones(dados_copias, turnos, jugadores_info, ciclo_J)

            #Si se exceden los 3 turnos, terminar el turno
            if (turnos > 3):
                esValido = True
            
            #Si quedan descartes disponibles y el jugador no termino sus 3 tiradas
            elif (turnos < 3 and cant_descartes > 0):
                mostrar_menu_con_descartes(cant_descartes)
                opcion = input("╠═►")

                #Opcion -1: Si el usuario quiere cancelar o salir
                if (opcion == "-1"):
                    menu_original(dados, nombres_jugadores, turnos, ciclo_J, ciclo_I)
                    turnos = deteccion_combinaciones(dados_copias, turnos, jugadores_info, ciclo_J)
                    mostrar_menu_con_descartes(cant_descartes)
                    opcion = input("╠═►")

                #Opcion 1: para sumar los dados y finalizar turno
                elif (opcion == "1"):
                    opcion = sumada_dados(dados, jugadores_info, ciclo_J)
                    if (opcion != "-1"):
                        turnos = 4
                        esValido = True
                
                #Opcion 2: para descartar dados y seguir jugando
                elif (opcion == "2"):
                    opcion = descarte_dados(dados)
                    dados_copias = copy_dados(dados)
                    if (opcion != "-1"):
                        turnos += 1 
                        cant_descartes -= 1
                        esValido = True
                
                #Opcion 3: para eliminar una combinacion y finalizar turno
                elif (opcion == "3"):
                    opcion = eliminacion_combinaciones(jugadores_info, ciclo_J, combinaciones)
                    if (opcion != "-1"):
                        turnos = 4
                        esValido = True
                
                #Opcion invalida: informar al usuario
                else:
                    print("╠" + "═" * 55 + "╣")
                    print("║Opcion invalida. Elegí 1, 2 o 3.                       ║") 
                    print("╚" + 55 * "═" + "╝")
        
            #Si no quedan descartes o ya se hicieron 3 tiradas, mostrar menu sin opcion a descarte
            else:
                #Menu sin opcion para descartar dados
                mostrar_menu_sin_descartes()

                #Pedir opcion al usuario
                opcion = input("╠═►")   
                
                if (opcion == "1"):
                    opcion = sumada_dados(dados, jugadores_info, ciclo_J)
                    if (opcion != "-1"):
                        turnos = 4
                        esValido = True
                
                elif (opcion == "2"):
                    opcion = eliminacion_combinaciones(jugadores_info, ciclo_J, combinaciones)
                    if (opcion != "-1"):
                        turnos = 4
                        esValido = True

                #Opcion invalida en menú sin descartes
                else:
                    print("╠" + "═" * 55 + "╣")
                    print("║Opcion invalida. Elegí 1 o 2.                          ║") 
                    print("╚" + 55 * "═" + "╝")

    #Retornar la cantidad final de turnos (normalmente 4 cuando termina el turno)
    return turnos


#Función que crea y devuelve una copia independiente de la lista de dados
def copy_dados(dados):                       
    dados_copia = []   #Inicializa una lista vacía para la copia

    #Recorre todos los elementos de la lista original 'dados'                  
    for i in range(len(dados)):       
        dados_copia.append(dados[i])  #Agrega cada dado a la nueva lista copia
                                           
    return dados_copia 


#Estructura, Ordenamiento y muestra de la hoja de la Generala
def hoja_generala(nombres_jugadores, combinaciones, jugadores_info): 
    """
    ¿Que hace la funcion?
    Imprime por pantalla una tabla que muestra el estado actual de la partida de Generala. En la tabla aparecen las combinaciones 
    posibles en la primera columna, y para cada jugadorse muestran los valores o puntajes que tienen para cada combinación.

    Creacion de Variables (Dentro de la Funcion):
    - longitud (int): indice del ultimo jugador para control de bordes
    - ancho_tabla (int): ancho fijo (en caracteres) que tiene cada columna de la tabla para que todo quede alineado.

    Parametros:
    - nombres_jugadores (List y String): Lista de Nombres de jugadores.:
    - combinaciones (list y str): Lista con los nombres de las combinaciones
    - jugadores_info (matriz y int): matriz que contiene la informacion de puntuaciones de cada jugador.
    """


    longitud = len(nombres_jugadores) - 1   #
    ancho_tabla = 15                       

    print("\n")

    # ─────────────── Mostrar tabla de combinaciones de los jugadores ───────────────
    # 1. Encabezado superior: Dibuja la linea superior con bordes y separadores
    print("╔" + ("═" * ancho_tabla),end="")
    for i in range(len(nombres_jugadores)):
            if (i >= 0 and i < longitud): 
                print("╦" + ("═" * ancho_tabla),end="") 
            else:
                print("╦" + ("═" * ancho_tabla) + "╗",end="")   

    # 2. Fila de nombres: Imprime la primera columna fija y luego los nombres de los jugadores centrados
    print("\n║  Combinacion  ║",end="")           
    for i in range(len(nombres_jugadores)):
            texto = nombres_jugadores[i]
            texto = centrar_texto(texto, ancho_tabla,3)
            print(texto + "║", end="")

    # 3. Linea divisoria debajo del encabezado de nombres, con bordes dobles y separadores
    print("\n╠" + ("═" * ancho_tabla) + "╬",end="")
    for i in range(len(nombres_jugadores)):
        if (i >= 0 and i < longitud):
            print("═" * ancho_tabla + "╬",end="")
        else:
            print("═" * ancho_tabla + "╣",end="")


    # 4. Cuerpo de la tabla: muestra cada combinación en la primera columna y los valores de cada jugador
    for i in range(len(combinaciones)):
            print()
            texto = combinaciones[i]
            texto = centrar_texto(texto, ancho_tabla,3)
            print("║" + texto + "║", end="")

            #Por cada jugador, imprime el valor correspondiente centrado en su columna
            for j in range(len(nombres_jugadores)):
                valor = jugadores_info[j][i]
                valor = str(valor)
                valor = centrar_texto(valor, ancho_tabla,3)
                print(valor + "║", end="")

            #Dibuja linea divisoria entre filas, o linea final si es la última fila
            if (i < len(combinaciones) - 1):
                print(("\n╠" + ("═" * ancho_tabla)) + ("╬" + ("═" * ancho_tabla)) * len(nombres_jugadores) + "╣", end="")
            else:
                print(("\n╚" + ("═" * ancho_tabla)) + ("╩" + ("═" * ancho_tabla)) * len(nombres_jugadores) + "╝", end="")

def mostrar_menu_ganadores(jugadores_info, nombres_jugadores):
    """
    ¿Que hace la funcion?
    Muestra el menu final de ganadores de la generala, ordenados de mayor a menor y indica al ganador por mayor puntuacion de la generala.

    Creacion de Variables (Dentro de la Funcion):
    - medallas (list): Definicion de medallas para los primeros tres lugares
    - puntajes_ordenados: Lista para puntajes ordenados
    - anchoMenu_Final (int): Ancho del menu de puntaje de generala

    Parametros:
    - nombres_jugadores (List y String): Lista de Nombres de jugadores.:
    - jugadores_info (matriz y int): matriz que contiene la informacion de puntuaciones de cada jugador.
    """
    medallas = ["🥇", "🥈", "🥉"] 
    jugadores_ordenados = []      
    puntajes_ordenados = []        
    anchoMenu_Final = 42
    
    #Extraer nombres y puntajes finales (posición 11) de cada jugador
    for i in range(len(nombres_jugadores)):
        jugadores_ordenados.append(nombres_jugadores[i])
        puntajes_ordenados.append(jugadores_info[i][11])

    #Ordenamiento descendente de puntajes y nombres (burbuja). Se utliza de forma inversa el Ordenamiento
    for i in range(len(puntajes_ordenados)):
        for j in range(len(puntajes_ordenados) - 1):
            if puntajes_ordenados[j] < puntajes_ordenados[j + 1]:

                #Intercambio de puntajes
                aux = puntajes_ordenados[j+1]
                puntajes_ordenados[j+1] = puntajes_ordenados[j]
                puntajes_ordenados[j] = aux

                #Intercambio paralelo de nombres para mantener correspondencia
                aux = jugadores_ordenados[j+1]
                jugadores_ordenados[j+1] = jugadores_ordenados[j]
                jugadores_ordenados[j] = aux

    # ─────────────── Mostrar menu de ganador de generala ───────────────
    #Impresión del encabezado del menú de ganadores
    print("╔" + "═" * anchoMenu_Final + "╗")
    print("║    🎉 ==== RESULTADOS FINALES ==== 🎉    ║")
    print("╠" + "═" * anchoMenu_Final + "╣")

    #Mostrar la lista de jugadores con sus puntajes y medallas para los 3 primeros
    for i in range(len(jugadores_ordenados)):
        if i < 3:
            texto = str(i+1) + ". " + jugadores_ordenados[i] + " - " + str(puntajes_ordenados[i]) +  " puntos " + medallas[i]
            print("║" + centrar_texto(texto, anchoMenu_Final - 1,1) + "║")
        else:
            texto = str(i+1) + ". "+ jugadores_ordenados[i] + " - " + str(puntajes_ordenados[i]) +  " puntos "
            print("║" + centrar_texto(texto, anchoMenu_Final,1) + "║")

    #Separador y título para el ganador
    print("╠" + "═" * anchoMenu_Final + "╣")
    print("║  ⭐ ==== GANADOR DE LA GENERALA ==== ⭐  ║")
    print("╠" + "═" * anchoMenu_Final + "╣")

    #Mensaje especial para el ganador (primer lugar)
    mensaje = "🏆 " + jugadores_ordenados[0] + " con " + str(puntajes_ordenados[0]) + " puntos 🏆"
    print("║" + centrar_texto(mensaje, 40, 3) + "║")

    print("╚" + "═" * anchoMenu_Final + "╝")

#Funcion de Deteccion, Mensaje y Valores de Combinaciones
def deteccion_combinaciones(dados_copias, turnos, jugadores_info, ciclo_J):
    """
    ¿Que hace la funcion?
    Esta funcion ve los dados actuales (dados_copias) para detectar si el jugador ha logrado alguna combinacion especial en su tirada, 
    como escalera, full, poker o generala. Segun la combinación detectada y el estado del jugador, asigna los puntos correspondientes en la tabla 
    jugadores_info y actualiza el estado del turno.
    Si la combinación ya fue usada antes por el jugador, muestra un mensaje para que elija otra opción. También maneja el caso especial de doble generala.

    Parametros:
    - turnos (int): Contador que indica cuántas tiradas 
    - jugadores_info (matriz y int): matriz que contiene la informacion de puntuaciones de cada jugador.
    - ciclo_J (int): indice del jugador actual en la lista 
    - dados_copias (List y int): Copia de la lista original de Dados

    Retorna:
    - Turnos
    """
    ancho = 55

    #Ordenar la lista de dados para facilitar la deteccion de combinaciones
    ordenamiento(dados_copias)

    #Detectar si se forman combinaciones especiales con los dados
    escalera = es_Escalera(dados_copias)
    full = es_Full(dados_copias)
    poker = es_Poker(dados_copias)
    generala = es_Generala(dados_copias)

    #Seccion para asignar puntos, bonus y mostrar mensajes según la combinacion detectada
    if escalera: 

        #Escalera directa (primera tirada y no usada aun)
        if (jugadores_info[ciclo_J][6] == 0 and turnos == 1):
            print("╠" + ancho * "═" + "╣")
            print("║¡Escalera directa!         +25 pts (20 + 5 de bonus)🎉 ║")
            print("╠" + ancho * "═" + "╣")
            esperar_tecla() 
            print("╚" + ancho * "═" + "╝")
            jugadores_info[ciclo_J][6] = 25
            turnos = 4
         # Escalera normal (no usada aun)
        elif (jugadores_info[ciclo_J][6] == 0 and turnos > 1):
            print("╠" + ancho * "═" + "╣")
            print("║¡Escalera!                                   +20 pts🎲 ║")
            print("╠" + ancho * "═" + "╣")
            esperar_tecla() 
            print("╚" + ancho * "═" + "╝")
            jugadores_info[ciclo_J][6] = 20
            turnos = 4
        else:
            print("║¡Ya usaste Escalera antes! Elige otra opción.          ║")
            
    elif full:
            #Full directo (primera tirada y no usado aun)
            if (jugadores_info[ciclo_J][7] == 0 and turnos == 1):
                print("╠" + ancho * "═" + "╣")
                print("║¡Full directo!             +35 pts (30 + 5 de bonus)🥳 ║")
                print("╠" + ancho * "═" + "╣")
                esperar_tecla() 
                print("╚" + ancho * "═" + "╝")
                jugadores_info[ciclo_J][7] = 35
                turnos = 4
            #Full normal (no usado aun)
            elif (jugadores_info[ciclo_J][7] == 0 and turnos > 1):
                print("╠" + ancho * "═" + "╣")
                print("║¡Full!                                       +30 pts🍽️ ║")
                print("╠" + ancho * "═" + "╣")
                esperar_tecla() 
                print("╚" + ancho * "═" + "╝")
                jugadores_info[ciclo_J][7] = 30
                turnos = 4
            else:
                print("║¡Ya usaste Full antes! Elegi tirar de nuevo o sumar.   ║")
        
    elif poker:
            #Poker directo (primera tirada y no usado aun)
            if (jugadores_info[ciclo_J][8] == 0 and turnos == 1):
                print("╠" + ancho * "═" + "╣")
                print("║¡Poker directo!            +45 pts (40 + 5 de bonus)💥 ║")
                print("╠" + ancho * "═" + "╣")
                esperar_tecla() 
                print("╚" + ancho * "═" + "╝")
                jugadores_info[ciclo_J][8] = 45
                turnos = 4
            #Poker normal (no usado aun)
            elif (jugadores_info[ciclo_J][8] == 0 and turnos > 1):
                print("╠" + ancho * "═" + "╣")
                print("║¡Poker!                                      +40 pts💣 ║")
                print("╠" + ancho * "═" + "╣")
                esperar_tecla() 
                print("╚" + ancho * "═" + "╝")
                jugadores_info[ciclo_J][8] = 40
                turnos = 4
            else:
                print("║¡Ya usaste Póker antes! Elige otra opción.             ║")
           
    elif generala:
            #Doble generala: si ya se anoto una generala previamente
            if (jugadores_info[ciclo_J][9] > 0):
                print("╠" + ancho * "═" + "╣")
                print("║¡¡DOBLE GENERALA!!                       +200 pts🏆🎲 ║")
                print("╠" + ancho * "═" + "╣")
                esperar_tecla() 
                print("╚" + ancho * "═" + "╝")
                jugadores_info[ciclo_J][9] = 200
            #Generala directa (primera tirada y no usada aún)
            elif (jugadores_info[ciclo_J][9] == 0 and turnos == 1):
                print("╠" + ancho * "═" + "╣")
                print("║¡GENERALA DIRECTA!         +55 pts (50 + 5 de bonus)🚨 ║")
                print("╠" + ancho * "═" + "╣")
                esperar_tecla() 
                print("╚" + ancho * "═" + "╝")
                jugadores_info[ciclo_J][9] = 55
                turnos = 4
            #Generala normal (no usada aun)
            elif (jugadores_info[ciclo_J][9] == 0 and turnos > 1):
                print("╠" + ancho * "═" + "╣")
                print("║¡Generala!                                    +50 pts⚡║")
                print("╠" + ancho * "═" + "╣")
                esperar_tecla() 
                print("╚" + ancho * "═" + "╝")
                jugadores_info[ciclo_J][9] = 50
                turnos = 4

    #No se formó ninguna combinación válida           
    else:
        print("╠" + ancho * "═" + "╣")
        print("║No se formo ninguna combinación.                       ║")
                        
    return turnos


"""
Programa principal del juego Generala.

Muestra un menu con opciones para iniciar partida, ver reglas o salir.
Cuando se inicia una partida:
- Solicita nombres de jugadores.
- Realiza rondas de juego donde cada jugador tira dados hasta 3 veces por turno.
- Calcula y actualiza puntajes segun combinaciones obtenidas.
- Muestra la tabla de puntajes despues de cada turno.
- Al finalizar la partida, muestra el ranking de ganadores.

Controla la interacción basica con el usuario y el flujo principal del juego.
"""
opcion = "" 
texto = "=== Bienvenido a la Generala Game ==="
texto = centrar_texto(texto, 40, 3)

# ─────────────── Mostrar menu de Inicio ───────────────
#Menu principal que se ejecuta mientras la opcion sea distinta de "3" (salir)
while (opcion != "3"):  

    #Encabezado del menu con bordes
    print("╔" + "═" * 40 + "╗")
    print("║" + texto + "║")         
    print("╠" + "═" * 40 + "╣")                                                                                       
    print("║1) Iniciar Partida                      ║")
    print("║2) Reglas de Generala                   ║")
    print("║3) Cerra Programa                       ║")
    print("╠" + "═" * 40 + "╣")
    print("║Seleccione la Opcion (1, 2 o 3)         ║")
    opcion = (input("╠═►"))

    #Si el usuario elige iniciar partida
    if (opcion == "1"):
        print("╚" + 40 * "═" + "╝")

        #Funcion para ingresar nombres de jugadores
        nombres_jugadores = ingreso_jugadores()

        #Lista con los nombres de las combinaciones del juego
        combinaciones = ["1","2","3","4","5","6","Escalera","Full","Poker","Generala","Doble. G","Total Puntos"]

        #Crear matriz para almacenar info de cada jugador, con 0, tamaño segun combinaciones y jugadores
        jugadores_info = [[0] * len(combinaciones) for i in range(len(nombres_jugadores))] 
            
        #Ciclo de rondas y turnos
        for ciclo_I in range(1): 

            #Ciclo por cada jugador
            for ciclo_J in range(len(nombres_jugadores)):
                dados = creacion_dados()
                dados_copia = copy_dados(dados)
                puntos_total = 0
                turnos = 1

                #Manejo de turnos mientras haya tiradas (maximo 3 tiradas)
                while (turnos < 4): 
                     
                    #Funcion que maneja descarte, suma y actualiza turnos y puntajes        
                    turnos = flujoDelJuego(dados, turnos, nombres_jugadores, jugadores_info,ciclo_I, ciclo_J, combinaciones, dados_copia)

                #Sumar puntos totales para el jugador actual, ignorando valores "---"
                for k in range(len(jugadores_info[0]) -1):
                    if (jugadores_info[ciclo_J][k] != "---"):
                        puntos_total += (jugadores_info[ciclo_J][k])
                    jugadores_info[ciclo_J][11] = puntos_total #Guardar total en ultima posicion

                #Mostrar la hoja con la puntuacion actualizada   
                hoja_generala(nombres_jugadores, combinaciones, jugadores_info)
                print()
                #Mostrar borde inferior del cuadro con puntuaciones
                print("╔" + ("═" * 15) + ("═" + "═" * 15) * len(nombres_jugadores) + "╗")    
                esperar_tecla() #Pausar para que el usuario vea resultados
                print("╚" + ("═" * 15) + ("═" + "═" * 15) * len(nombres_jugadores) + "╝")    

        print("\n")
        #Mostrar el menu con ganadores al finalizar la partida
        mostrar_menu_ganadores(jugadores_info, nombres_jugadores)
        print("╔" + "═" * 42 + "╗")  
        esperar_tecla() 
        print("╚" + "═" * 42 + "╝") 
        print("\n")

    #Si el usuario elige ver las reglas
    elif (opcion == "2"):
        print("╚" + 40 * "═" + "╝")
        menu_reglas() #Funcion que muestra reglas del juego

    #Si el usuario elige salir del programa
    elif (opcion == "3"):
        print("╠" + 40 * "═" + "╣")
        print("║Fin del Programa.                       ║")
        print("╚" + 40 * "═" + "╝")

    #Si el usuario ingresa cualquier otra opción no valida
    else:
        print("╠" + 40 * "═" + "╣")
        print("║Opcion invalida. elija una opcion.      ║")
        print("╚" + 40 * "═" + "╝\n")