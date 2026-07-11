import pandas as pd


def construir_matriz(seq1, seq2, match, mismatch, gap):
    """
    Construye la matriz de puntuación utilizando
    el algoritmo Needleman-Wunsch.
    """

    seq1 = seq1.upper()
    seq2 = seq2.upper()

    filas = len(seq1) + 1
    columnas = len(seq2) + 1

    # ============================
    # Crear matriz
    # ============================

    matriz = []

    for i in range(filas):

        fila = []

        for j in range(columnas):

            fila.append(0)

        matriz.append(fila)

    pasos = []
    explicaciones = []

    # ============================
    # Inicializar primera columna
    # ============================

    for i in range(1, filas):

        matriz[i][0] = matriz[i - 1][0] + gap

    # ============================
    # Inicializar primera fila
    # ============================

    for j in range(1, columnas):

        matriz[0][j] = matriz[0][j - 1] + gap

    pasos.append([fila[:] for fila in matriz])

    # ============================
    # Llenar matriz
    # ============================

    for i in range(1, filas):

        for j in range(1, columnas):

            letra1 = seq1[i - 1]
            letra2 = seq2[j - 1]

            if letra1 == letra2:

                diagonal = matriz[i - 1][j - 1] + match
                tipo = "MATCH"

            else:

                diagonal = matriz[i - 1][j - 1] + mismatch
                tipo = "MISMATCH"

            arriba = matriz[i - 1][j] + gap

            izquierda = matriz[i][j - 1] + gap

            mejor = max(
                diagonal,
                arriba,
                izquierda
            )

            matriz[i][j] = mejor

            pasos.append(
                [fila[:] for fila in matriz]
            )

            if mejor == diagonal:

                decision = "Diagonal ↖"

            elif mejor == arriba:

                decision = "Arriba ↑"

            else:

                decision = "Izquierda ←"

            explicaciones.append({

                "fila": i,

                "columna": j,

                "base1": letra1,

                "base2": letra2,

                "tipo": tipo,

                "diagonal": diagonal,

                "arriba": arriba,

                "izquierda": izquierda,

                "resultado": mejor,

                "decision": decision

            })

    columnas_df = ["-"]

    for indice, letra in enumerate(seq2):

        columnas_df.append(
            f"{letra}{indice+1}"
        )

    filas_df = ["-"]

    for indice, letra in enumerate(seq1):

        filas_df.append(
            f"{letra}{indice+1}"
        )

    matriz_df = pd.DataFrame(
        matriz,
        index=filas_df,
        columns=columnas_df
    )

    return matriz_df, pasos, explicaciones

def traceback(seq1, seq2, matriz, match, mismatch, gap):
    """
    Reconstruye el alineamiento óptimo
    mediante traceback.
    """

    seq1 = seq1.upper()
    seq2 = seq2.upper()

    i = len(seq1)
    j = len(seq2)

    alineacion1 = ""
    alineacion2 = ""

    while i > 0 or j > 0:

        # Movimiento diagonal
        if i > 0 and j > 0:

            if seq1[i - 1] == seq2[j - 1]:
                puntaje = match
            else:
                puntaje = mismatch

            if matriz.iloc[i, j] == matriz.iloc[i - 1, j - 1] + puntaje:

                alineacion1 = seq1[i - 1] + alineacion1
                alineacion2 = seq2[j - 1] + alineacion2

                i -= 1
                j -= 1

                continue

        # Movimiento arriba
        if i > 0 and matriz.iloc[i, j] == matriz.iloc[i - 1, j] + gap:

            alineacion1 = seq1[i - 1] + alineacion1
            alineacion2 = "-" + alineacion2

            i -= 1

            continue

        # Movimiento izquierda
        if j > 0:

            alineacion1 = "-" + alineacion1
            alineacion2 = seq2[j - 1] + alineacion2

            j -= 1

    return alineacion1, alineacion2


def obtener_score(matriz):
    """
    Devuelve el score final.
    """

    return matriz.iloc[-1, -1]


def mostrar_alineamiento(al1, al2):
    """
    Crea una línea con | cuando hay coincidencias.
    """

    linea = ""

    for a, b in zip(al1, al2):

        if a == b:
            linea += "|"
        else:
            linea += " "

    return linea


def validar_secuencias(seq1, seq2):
    """
    Verifica que solo existan bases de ADN.
    """

    permitidos = ["A", "T", "G", "C"]

    seq1 = seq1.upper()
    seq2 = seq2.upper()

    for letra in seq1:

        if letra not in permitidos:
            return False

    for letra in seq2:

        if letra not in permitidos:
            return False

    return True