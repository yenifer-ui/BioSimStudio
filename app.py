import streamlit as st

from algorithms.needleman import (
    construir_matriz,
    traceback,
    obtener_score,
    mostrar_alineamiento,
    validar_secuencias
)

from algorithms.debruijn import (
    construir_grafo,
    preguntas
)


st.set_page_config(

    page_title="BioSim Studio",

    page_icon="🧬",

    layout="wide"

)


st.title("🧬 BioSim Studio")

st.subheader("Simulador 1 • Needleman-Wunsch")

st.markdown("---")


st.info(
"""
Este simulador permite construir paso a paso
la matriz del algoritmo Needleman-Wunsch
para realizar alineamiento global de secuencias.
"""
)


col1, col2 = st.columns(2)


with col1:

    seq1 = st.text_input(

        "Primera secuencia",

        value="ATGC"

    )


with col2:

    seq2 = st.text_input(

        "Segunda secuencia",

        value="ATCC"

    )


st.markdown("---")

st.subheader("Parámetros del algoritmo")


c1, c2, c3 = st.columns(3)


with c1:

    match = st.number_input(

        "Match",

        value=1

    )


with c2:

    mismatch = st.number_input(

        "Mismatch",

        value=-1

    )


with c3:

    gap = st.number_input(

        "Gap",

        value=-2

    )


st.markdown("---")


if st.button("🧬 Construir Matriz"):


    if not validar_secuencias(seq1, seq2):

        st.error(
            "Solo se permiten las bases A, T, G y C."
        )

        st.stop()


    barra = st.progress(0)


    for i in range(100):

        barra.progress(i + 1)


    matriz, pasos, explicaciones = construir_matriz(

        seq1,

        seq2,

        match,

        mismatch,

        gap

    )


    st.success("Matriz construida correctamente.")


    st.markdown("---")

    st.subheader("Matriz de puntuación")

    st.dataframe(
        matriz,
        use_container_width=True
    )


    st.markdown("---")

    st.subheader("Construcción paso a paso")


    paso = st.slider(

        "Seleccione un paso",

        0,

        len(pasos)-1,

        0

    )


    st.dataframe(

        pasos[paso],

        use_container_width=True

    )
        # ============================
    # Explicación del paso
    # ============================

    if paso > 0:

        info = explicaciones[paso - 1]

        st.markdown("## 🧬 Explicación del paso")

        colA, colB = st.columns(2)

        with colA:

            st.write(f"**Base de la Secuencia 1:** {info['base1']}")
            st.write(f"**Base de la Secuencia 2:** {info['base2']}")
            st.write(f"**Tipo:** {info['tipo']}")

        with colB:

            st.write(f"**Diagonal:** {info['diagonal']}")
            st.write(f"**Arriba:** {info['arriba']}")
            st.write(f"**Izquierda:** {info['izquierda']}")

        st.success(
            f"Decisión tomada: {info['decision']}"
        )

        st.info(
            f"Valor almacenado en la matriz: {info['resultado']}"
        )

    st.markdown("---")

    # ============================
    # Alineamiento
    # ============================

    alineacion1, alineacion2 = traceback(

        seq1,

        seq2,

        matriz,

        match,

        mismatch,

        gap

    )

    linea = mostrar_alineamiento(
        alineacion1,
        alineacion2
    )

    st.subheader("🧬 Alineamiento obtenido")

    st.code(alineacion1)

    st.code(linea)

    st.code(alineacion2)

    # ============================
    # Score
    # ============================

    score = obtener_score(matriz)

    st.success(
        f"Score final del alineamiento: {score}"
    )

    st.markdown("---")

    # ============================
    # Ayuda guiada
    # ============================

    with st.expander("📚 Ayuda guiada"):

        st.write("""
1. Introduzca las dos secuencias de ADN.

2. Defina los valores de Match,
Mismatch y Gap.

3. Presione **Construir Matriz**.

4. Utilice el deslizador para observar
cómo se llena la matriz.

5. Analice el alineamiento obtenido.
""")

    # ============================
    # Autoevaluación
    # ============================

    st.markdown("## 🎓 Autoevaluación")

    respuesta = st.radio(

        "¿Qué representa el Score Final?",

        [

            "Número de nucleótidos",

            "La puntuación del mejor alineamiento",

            "Cantidad de filas",

            "Cantidad de columnas"

        ]

    )

    if respuesta == "La puntuación del mejor alineamiento":

        st.success("✅ ¡Respuesta correcta!")

    else:

        st.warning("❌ Respuesta incorrecta.")

    st.markdown("---")

    st.caption(
        "BioSim Studio • Simulador educativo del algoritmo Needleman-Wunsch"
    )
    # ==========================================================
# SIMULADOR 2
# ENSAMBLE MEDIANTE GRAFOS DE DE BRUIJN
# ==========================================================

st.markdown("---")
st.title("🧩 Simulador 2: Ensamble mediante Grafos de De Bruijn")

st.write("""
Este simulador permite comprender cómo funciona el algoritmo de
ensamblaje de fragmentos utilizando grafos de De Bruijn.

El proceso consiste en:

1. Introducir una secuencia de ADN.
2. Generar automáticamente los k-mers.
3. Construir el grafo.
4. Visualizar los nodos.
5. Visualizar las conexiones.
6. Reconstruir la secuencia original.
""")

secuencia = st.text_input(
    "Secuencia de ADN",
    value="ATGCGAT"
)

k = st.slider(
    "Tamaño del k-mer",
    min_value=2,
    max_value=6,
    value=3
)

if st.button("Construir Grafo"):

    resultado = construir_grafo(
        secuencia,
        k
    )

    if resultado is None:

        st.error(
            "La secuencia solo puede contener A, T, C y G."
        )

    else:

        st.header("Paso 1. Fragmentación en k-mers")

        st.dataframe(
            resultado["kmers"],
            use_container_width=True
        )

        st.success(
            f"Se generaron {len(resultado['kmers'])} k-mers."
        )

        st.markdown("---")

        st.header("Paso 2. Nodos del grafo")

        st.dataframe(
            resultado["nodes"],
            use_container_width=True
        )

        st.info(
            f"Total de nodos: {len(resultado['nodes'])}"
        )

        st.markdown("---")

        st.header("Paso 3. Aristas")

        st.dataframe(
            resultado["edges"],
            use_container_width=True
        )

        st.info(
            f"Total de conexiones: {len(resultado['edges'])}"
        )

        st.markdown("---")
        st.header("Paso 4. Representación del grafo")

        st.write(
            """
Cada nodo representa un prefijo o un sufijo de longitud k−1.
Las flechas indican cómo se conectan los fragmentos.
"""
        )

        for conexion in resultado["graph"]:

            st.code(conexion)

        st.markdown("---")

        st.header("Paso 5. Reconstrucción de la secuencia")

        st.success(
            f"Secuencia reconstruida: {resultado['sequence']}"
        )

        st.markdown("---")

        st.header("Paso 6. Construcción paso a paso")

        paso = st.slider(
            "Seleccione un paso del ensamblaje",
            1,
            len(resultado["steps"]),
            1,
            key="debruijn_slider"
        )

        info = resultado["steps"][paso - 1]

        st.write(f"**Paso:** {info['Paso']}")
        st.write(f"**K-mer:** {info['K-mer']}")
        st.write(f"**Nodo origen:** {info['Origen']}")
        st.write(f"**Nodo destino:** {info['Destino']}")

        st.info(
            resultado["explicaciones"][paso - 1]["mensaje"]
        )

        st.markdown("---")

        st.header("💡 Ayuda guiada")

        st.info("""
1. El programa divide la secuencia en pequeños fragmentos llamados k-mers.

2. Cada k-mer genera dos nodos:
   • Prefijo
   • Sufijo

3. Se crea una conexión entre ambos nodos.

4. Todas las conexiones forman el grafo de De Bruijn.

5. Finalmente, el recorrido del grafo permite reconstruir la secuencia original.
""")

        st.markdown("---")

        st.header("📝 Autoevaluación")

        preguntas_test = preguntas()

        for indice, pregunta in enumerate(preguntas_test):

            st.write(f"### Pregunta {indice+1}")

            respuesta = st.radio(

                pregunta["pregunta"],

                pregunta["opciones"],

                key=f"pregunta_{indice}"

            )

            if st.button(

                f"Verificar {indice+1}",

                key=f"boton_{indice}"

            ):

                if respuesta == pregunta["opciones"][pregunta["correcta"]]:

                    st.success("✅ Respuesta correcta")

                else:

                    st.error("❌ Respuesta incorrecta")

        st.markdown("---")

        st.header("📘 Investigación del algoritmo")

        st.write("""
Los grafos de De Bruijn son una de las técnicas más utilizadas para el ensamblaje
de genomas a partir de lecturas cortas obtenidas por secuenciación masiva.

Cada lectura se divide en fragmentos de longitud k (k-mers). Los prefijos y
sufijos de estos fragmentos forman los nodos del grafo, mientras que los
k-mers representan las conexiones entre ellos.

Posteriormente, un recorrido apropiado del grafo permite reconstruir la
secuencia original con alta eficiencia.
""")

        st.markdown("---")

        st.header("📚 Explicación del proceso de ensamblaje")

        st.write("""
1. Se recibe una secuencia de ADN.

2. Se generan automáticamente todos los k-mers.

3. Cada k-mer produce un nodo origen y un nodo destino.

4. Se construyen todas las conexiones.

5. El conjunto de conexiones forma el grafo de De Bruijn.

6. El recorrido del grafo reconstruye la secuencia inicial.
""")

        st.markdown("---")

        st.caption(
            "BioSim Studio • Simulador educativo de Grafos de De Bruijn"
        )