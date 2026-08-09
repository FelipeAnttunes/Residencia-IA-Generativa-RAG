import os
import numpy as np
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

# Função para obter embedding
def get_embedding(text):
    response = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=text
    )

    embedding = response.data[0].embedding

    return embedding, response

# Distância Euclidiana
def distancia_euclidiana(embedding_a, embedding_b):
    embedding_a = np.array(embedding_a)
    embedding_b = np.array(embedding_b)

    return float(np.linalg.norm(embedding_a - embedding_b))


# Similaridade de Cosseno
def similaridade_cosseno(embedding_a, embedding_b):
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

# Distância de Cosseno
def distancia_cosseno(embedding_a, embedding_b):
    return float(
        1.0 - similaridade_cosseno(embedding_a, embedding_b)
    )

frase_ancora = "O passageiro embarcou em um avião para viajar."

frases_comparacao = [
    (
        "Similar",
        "O passageiro viajou de avião para visitar sua família."
    ),
    (
        "Relacionado",
        "O aeroporto estava cheio de pessoas esperando seus voos."
    ),
    (
        "Diferente",
        "O computador apresentou um problema durante a atualização do sistema."
    ),
    (
        "Oposto",
        "O passageiro cancelou a viagem e decidiu permanecer em casa."
    )
]

embedding_ancora, response = get_embedding(frase_ancora)

embeddings_comparacao = []

for categoria, frase in frases_comparacao:

    embedding, response = get_embedding(frase)

    embeddings_comparacao.append(
        np.array(embedding, dtype=np.float32)
    )

# Calculando as distâncias e similaridades
resultados = []

for (categoria, frase), embedding in zip(
    frases_comparacao,
    embeddings_comparacao
):

    resultados.append({
        "Categoria": categoria,
        "Frase": frase,
        "Distância Euclidiana": round(
            distancia_euclidiana(
                embedding_ancora,
                embedding
            ),
            4
        ),
        "Similaridade Cosseno": round(
            similaridade_cosseno(
                embedding_ancora,
                embedding
            ),
            4
        ),
        "Distância Cosseno": round(
            distancia_cosseno(
                embedding_ancora,
                embedding
            ),
            4
        )
    })


df_resultados = pd.DataFrame(resultados)

print(df_resultados)