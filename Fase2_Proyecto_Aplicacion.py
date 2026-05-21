
"""
Proyecto de Aplicación · Fase II
Sistema de Orientación Vocacional
Integrantes: 
Erik Otto Neftali Pop Buenafe (202608929),
Bertha Luisa Fernanda Recancoj Hernández (202608930),
Kenny Denis Martin Cacao Botzoc (202608918)
Fecha: 21/05/2026
Descripción: Cuestionario binario que recomienda una carrera
             universitaria según el perfil del usuario.
"""

# =============================================================================
# FUNCIONES DEL SISTEMA
# =============================================================================

def mostrar_bienvenida():
    """
    Imprime el encabezado del cuestionario y las instrucciones para el usuario.

    Parámetros: ninguno
    Retorna: None
    """
    print("=" * 62)
    print("      SISTEMA DE ORIENTACIÓN VOCACIONAL")
    print("      Universidad Mesoamericana — Sede Alta Verapaz")
    print("      Programación I  ·  Fase II  ·  2026")
    print("=" * 62)
    print()
    print("Bienvenido/a al Sistema de Orientación Vocacional.")
    print("Este cuestionario te ayudará a identificar el área")
    print("universitaria que mejor se adapta a tu perfil.")
    print()
    print("Instrucciones:")
    print("  - Responde cada pregunta con S (Sí) o N (No).")
    print("  - Sé honesto/a; no hay respuestas correctas ni incorrectas.")
    print("  - Al final recibirás una recomendación personalizada.")
    print()
    print("-" * 62)
    print()


def leer_respuesta(numero_pregunta, texto_pregunta):
    """
    Muestra la pregunta numerada y solicita una respuesta válida.

    Parámetros:
        numero_pregunta (int): número de la pregunta (1 … N).
        texto_pregunta  (str): enunciado de la pregunta.

    Retorna:
        bool — True si el usuario respondió 'S' / 's',
               False si respondió 'N' / 'n'.

    Validación: repite la solicitud con un ciclo while hasta obtener
    un valor que sea 'S', 's', 'N' o 'n'. Mayúsculas y minúsculas
    se tratan de forma equivalente mediante .upper().
    """
    while True:
        print(f"  Pregunta {numero_pregunta}: {texto_pregunta}")
        entrada = input("  Tu respuesta (S/N): ").strip().upper()

        if entrada in ("S", "N"):
            print()
            return entrada == "S"

        # Respuesta inválida: informar al usuario y reintentar.
        print("  *** Entrada no válida. Escribe S para Sí o N para No. ***\n")


def acumular_puntaje(respuesta, area, puntajes):
    """
    Incrementa en 1 el puntaje del área si la respuesta es positiva.

    Parámetros:
        respuesta (bool): True → el usuario respondió Sí.
        area      (int):  índice del área vocacional (0 a 3).
        puntajes  (list): lista de cuatro enteros con los puntajes actuales.

    Retorna:
        list — la lista puntajes con la posición 'area' incrementada en 1
               si respuesta es True; sin cambios si es False.
    """
    if respuesta:
        puntajes[area] += 1
    return puntajes


def determinar_area_ganadora(puntajes):
    """
    Devuelve el índice del área con mayor puntaje.

    Política de desempate — Opción A: Prioridad determinista por orden declarado.
    Si dos o más áreas obtienen el mismo puntaje máximo, gana la que aparece
    primero en la lista (índice menor). Esta política es simple, predecible y
    totalmente reproducible: los mismos datos siempre producen el mismo resultado,
    lo que resulta adecuado para un cuestionario vocacional introductorio donde
    la transparencia del algoritmo es más valiosa que la sofisticación.

    Parámetros:
        puntajes (list): lista de cuatro enteros.

    Retorna:
        int — índice del área ganadora (0, 1, 2 ó 3).
    """
    # Búsqueda clásica del máximo con control explícito del índice.
    # Se inicia en 0 y solo se actualiza cuando se encuentra un puntaje
    # ESTRICTAMENTE mayor; en empate el primer índice queda conservado.
    indice_ganador = 0
    for i in range(1, len(puntajes)):
        if puntajes[i] > puntajes[indice_ganador]:
            indice_ganador = i

    return indice_ganador


def mostrar_resultado(indice_area, nombres_areas, puntajes):
    """
    Imprime el área recomendada, el desglose de puntajes y carreras sugeridas.

    Parámetros:
        indice_area   (int):  índice del área ganadora.
        nombres_areas (list): nombres de las cuatro áreas vocacionales.
        puntajes      (list): puntajes finales por área.

    Retorna: None

    Las carreras mostradas provienen del documento de requisitos del proyecto
    (Fase I), donde cada carrera tiene condiciones lógicas definidas.
    """
    # Carreras sugeridas por área, derivadas del documento de requisitos.
    carreras_por_area = [
        [
            "Ingeniería en Sistemas de Información  (requiere: Matemáticas + Programación + Informática)",
            "Ingeniería en Agronomía                (requiere: Campo/Naturaleza + Matemáticas)",
        ],
        [
            "Profesorado en Comunicación            (requiere: Docencia + Creatividad)",
            "Profesorado en Historia                (requiere: Docencia + Argumentación)",
            "Licenciatura en Ciencias Jurídicas     (requiere: Argumentación)",
        ],
        [
            "Licenciatura en Trabajo Social         (requiere: Servicio + Argumentación)",
            "Profesorado en Pedagogía               (requiere: Docencia + Servicio a personas)",
        ],
        [
            "Licenciatura en Administración de Empresas (requiere: Negocios + Matemáticas)",
        ],
    ]

    print()
    print("=" * 62)
    print("      RESULTADO DE TU ORIENTACIÓN VOCACIONAL")
    print("=" * 62)
    print()
    print("  Puntajes obtenidos por área:")
    print()

    puntaje_maximo = max(puntajes)

    for i, nombre in enumerate(nombres_areas):
        # Barra visual proporcional al puntaje.
        barrita = "■" * puntajes[i] + "□" * (puntaje_maximo - puntajes[i])
        marca = " ← RECOMENDADA" if i == indice_area else ""
        print(f"  [{i}] {nombre:<36} {puntajes[i]:>2} pt  {barrita}{marca}")

    print()
    print("-" * 62)
    print()
    area_recomendada = nombres_areas[indice_area]
    print(f"  Tu área vocacional recomendada es:")
    print(f"    {area_recomendada.upper()}")
    print()
    print("  Carreras sugeridas en esta área:")
    for carrera in carreras_por_area[indice_area]:
        print(f"    •  {carrera}")
    print()
    print("-" * 62)
    print("  NOTA: Esta recomendación es orientativa y no sustituye")
    print("  la asesoría de un orientador vocacional profesional.")
    print("=" * 62)
    print()


# =============================================================================
# PROGRAMA PRINCIPAL
# =============================================================================

def main():
    """
    Función principal del Sistema de Orientación Vocacional.

    Orquesta las llamadas a las funciones del sistema en el orden establecido
    por la Fase II del proyecto. No realiza cálculos directamente; toda la
    lógica vive en las funciones especializadas.
    """

    # -------------------------------------------------------------------------
    # 1. Saludar al usuario y mostrar instrucciones.
    # -------------------------------------------------------------------------
    mostrar_bienvenida()

    # -------------------------------------------------------------------------
    # 2. Declarar las listas del modelo de datos (listas paralelas).
    #
    #    Las 10 preguntas provienen del Banco de Preguntas definido en la Fase I
    #    (proposiciones P, Q, R, S, T, U, V, W, X, Z del documento de requisitos).
    # -------------------------------------------------------------------------
    preguntas = [
        "¿Te gustan las matemáticas o el razonamiento lógico?",           # P
        "¿Disfrutas programar o resolver problemas con tecnología?",       # Q
        "¿Te atrae trabajar con computadoras y sistemas?",                 # R
        "¿Te interesa la biología, química o ciencias de la salud?",       # S
        "¿Disfrutas ayudar, orientar o cuidar a otras personas?",          # T
        "¿Se te facilita argumentar, debatir o analizar normas?",          # U
        "¿Disfrutas diseñar, dibujar o crear cosas nuevas?",               # V
        "¿Te motiva dirigir proyectos o emprender un negocio?",            # W
        "¿Te interesa el campo, la naturaleza o la producción agrícola?",  # X
        "¿Disfrutas enseñar, comunicar o transmitir conocimiento?",        # Z
    ]

    # Lista paralela: índice del área vocacional de cada pregunta.
    #   0 → Ciencia y Tecnología
    #   1 → Artes y Humanidades
    #   2 → Ciencias Sociales y de la Salud
    #   3 → Negocios y Empresarial
    areas_pregunta = [
        0,   # P — Matemáticas / razonamiento     → Ciencia y Tecnología
        0,   # Q — Programación / tecnología       → Ciencia y Tecnología
        0,   # R — Informática / sistemas          → Ciencia y Tecnología
        2,   # S — Biología / salud                → Ciencias Sociales y de la Salud
        2,   # T — Servicio / ayuda a personas     → Ciencias Sociales y de la Salud
        1,   # U — Argumentación / leyes           → Artes y Humanidades
        1,   # V — Diseño / creatividad            → Artes y Humanidades
        3,   # W — Negocios / emprendimiento       → Negocios y Empresarial
        0,   # X — Campo / naturaleza / agronomía  → Ciencia y Tecnología
        2,   # Z — Docencia / comunicación         → Ciencias Sociales y de la Salud
    ]

    # Acumulador de puntajes: una posición por área, inicializadas en cero.
    puntajes = [0, 0, 0, 0]

    # Nombres de las áreas en el mismo orden que los índices de puntajes.
    nombres_areas = [
        "Ciencia y Tecnología",
        "Artes y Humanidades",
        "Ciencias Sociales y de la Salud",
        "Negocios y Empresarial",
    ]

    # -------------------------------------------------------------------------
    # 3. Recorrer cada pregunta y acumular puntajes.
    # -------------------------------------------------------------------------
    for i in range(len(preguntas)):
        respuesta = leer_respuesta(i + 1, preguntas[i])
        puntajes = acumular_puntaje(respuesta, areas_pregunta[i], puntajes)

    # -------------------------------------------------------------------------
    # 4. Determinar el área ganadora aplicando la política de desempate.
    # -------------------------------------------------------------------------
    indice_ganador = determinar_area_ganadora(puntajes)

    # -------------------------------------------------------------------------
    # 5. Mostrar el resultado al usuario.
    # -------------------------------------------------------------------------
    mostrar_resultado(indice_ganador, nombres_areas, puntajes)


# Punto de entrada estándar de Python.
if __name__ == "__main__":
    main()