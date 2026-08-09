import numpy as np
from sentence_transformers import SentenceTransformer

def distancia_euclidiana(embedding_a, embedding_b):
    """Defini distancia euclidiana entre dois embeddings."""
    embedding_a = np.array(embedding_a)
    embedding_b = np.array(embedding_b)

    return float(np.linalg.norm(embedding_a - embedding_b))


def similaridade_cosseno(embedding_a, embedding_b):
    """Defini similaridade de cosseno entre dois embeddings."""
    embedding_a = np.array(embedding_a)
    embedding_b = np.array(embedding_b)

    norma_a = np.linalg.norm(embedding_a)
    norma_b = np.linalg.norm(embedding_b)

    if norma_a == 0 or norma_b == 0:
        return 0.0

    return float(
        np.dot(embedding_a, embedding_b)
        / (norma_a * norma_b)
    )


def distancia_cosseno(embedding_a, embedding_b):
    """Defini distância de cosseno entre dois embeddings."""
    return float(1.0 - similaridade_cosseno(embedding_a, embedding_b))


# Modelo que gera os embeddings
modelo = SentenceTransformer("all-MiniLM-L6-v2")


termos = [
    "gato",
    "felino",
    "cachorro",
    "carro",
    "caminhão",
    "moto",
    "banana",
    "maça",
    "goiaba"
]

vetores = modelo.encode(termos)

comparacoes = [
    ("gato", "felino"),
    ("gato", "cachorro"),
    ("carro", "caminhão"),
    ("carro", "moto"),
    ("banana", "maça"),
    ("banana", "goiaba")
]

# Calculando as distâncias e similaridades
for termo_a, termo_b in comparacoes:

    embedding_a = vetores[termos.index(termo_a)]
    embedding_b = vetores[termos.index(termo_b)]

    print("-" * 30)
    print(f"{termo_a} x {termo_b}")

    print(
        "Distância Euclidiana:",
        distancia_euclidiana(embedding_a, embedding_b)
    )

    print(
        "Similaridade de Cosseno:",
        similaridade_cosseno(embedding_a, embedding_b)
    )

    print(
        "Distância de Cosseno:",
        distancia_cosseno(embedding_a, embedding_b)
    )
