import streamlit as st

from algorithms.needleman import (
    construir_matriz,
    traceback,
    obtener_score,
    mostrar_alineamiento,
    validar_secuencias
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