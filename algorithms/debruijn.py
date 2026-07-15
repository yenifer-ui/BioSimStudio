from collections import defaultdict
import pandas as pd


class DeBruijnGraph:

    def __init__(self, sequence, k):

        self.sequence = sequence.upper().replace(" ", "")
        self.k = k

        self.kmers = []

        self.nodes = set()

        self.edges = []

        self.graph = defaultdict(list)

        self.steps = []

        self.explanations = []

    # ==========================================
    # Validación
    # ==========================================

    def validate(self):

        if len(self.sequence) == 0:
            return False

        for base in self.sequence:

            if base not in ["A", "T", "C", "G"]:

                return False

        return True

    # ==========================================
    # Generar Kmers
    # ==========================================

    def generate_kmers(self):

        self.kmers = []

        for i in range(len(self.sequence) - self.k + 1):

            kmer = self.sequence[i:i+self.k]

            self.kmers.append(kmer)

        return self.kmers

    # ==========================================
    # Construir Grafo
    # ==========================================

    def build_graph(self):

        self.nodes.clear()

        self.edges.clear()

        self.graph.clear()

        self.steps.clear()

        self.explanations.clear()

        for numero, kmer in enumerate(self.kmers, start=1):

            origen = kmer[:-1]

            destino = kmer[1:]

            self.nodes.add(origen)

            self.nodes.add(destino)

            self.edges.append((origen, destino))

            self.graph[origen].append(destino)

            self.steps.append({

                "Paso": numero,

                "K-mer": kmer,

                "Origen": origen,

                "Destino": destino

            })

            self.explanations.append({

                "kmer": kmer,

                "mensaje":

                f"El k-mer {kmer} crea una conexión "

                f"entre {origen} y {destino}."

            })

    # ==========================================
    # Tabla de nodos
    # ==========================================

    def nodes_dataframe(self):

        lista = []

        for nodo in sorted(self.nodes):

            lista.append({

                "Nodo": nodo

            })

        return pd.DataFrame(lista)

    # ==========================================
    # Tabla de aristas
    # ==========================================

    def edges_dataframe(self):

        lista = []

        for origen, destino in self.edges:

            lista.append({

                "Origen": origen,

                "Destino": destino

            })

        return pd.DataFrame(lista)

    # ==========================================
    # Tabla de kmers
    # ==========================================

    def kmers_dataframe(self):

        datos = []

        for i, kmer in enumerate(self.kmers):

            datos.append({

                "Número": i + 1,

                "K-mer": kmer

            })

        return pd.DataFrame(datos)

    # ==========================================
    # Reconstrucción
    # ==========================================

    def reconstruct_sequence(self):

        if len(self.kmers) == 0:

            return ""

        sequence = self.kmers[0]

        for kmer in self.kmers[1:]:

            sequence += kmer[-1]

        return sequence

    # ==========================================
    # Lista de conexiones
    # ==========================================

    def graph_text(self):

        texto = []

        for origen in sorted(self.graph.keys()):

            destinos = ", ".join(self.graph[origen])

            texto.append(

                f"{origen} → {destinos}"

            )

        return texto


# ===================================================
# Función principal
# ===================================================

def construir_grafo(sequence, k):

    algoritmo = DeBruijnGraph(sequence, k)

    if not algoritmo.validate():

        return None

    algoritmo.generate_kmers()

    algoritmo.build_graph()

    return {

        "kmers": algoritmo.kmers_dataframe(),

        "nodes": algoritmo.nodes_dataframe(),

        "edges": algoritmo.edges_dataframe(),

        "graph": algoritmo.graph_text(),

        "steps": algoritmo.steps,

        "explicaciones": algoritmo.explanations,

        "sequence": algoritmo.reconstruct_sequence()

    }


# ===================================================
# Autoevaluación
# ===================================================

def preguntas():

    return [

        {

            "pregunta":

            "¿Qué representa un nodo en un grafo de De Bruijn?",

            "opciones":[

                "Un nucleótido",

                "Un prefijo o sufijo de longitud k−1",

                "Toda la secuencia"

            ],

            "correcta":1

        },

        {

            "pregunta":

            "¿Qué representa una arista?",

            "opciones":[

                "Un k-mer",

                "Una proteína",

                "Un cromosoma"

            ],

            "correcta":0

        },

        {

            "pregunta":

            "¿Cuál es el objetivo del grafo?",

            "opciones":[

                "Traducir proteínas",

                "Reconstruir una secuencia",

                "Calcular mutaciones"

            ],

            "correcta":1

        }

    ]