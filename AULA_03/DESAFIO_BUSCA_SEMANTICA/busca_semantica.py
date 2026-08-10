import os
import re
import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)


PASTA_MARKDOWN = "../../AULA_02/MARKDOWN"

ARQUIVOS = [
    "bioetica_e_ia.md",
    "escrita_academica_ia.md",
    "twitter_algoritmo.md"
]

QUERY = "O que é autonomia e opacidade algorítmica?"

TOP_K = 3

"""vários textos em uma única requisição."""
def gerar_embeddings(textos):

    response = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=textos
    )

    return [
        np.array(item.embedding, dtype=np.float32)
        for item in response.data
    ]


def similaridade_cosseno(vec1, vec2):

    norma_1 = np.linalg.norm(vec1)
    norma_2 = np.linalg.norm(vec2)

    if norma_1 == 0 or norma_2 == 0:
        return 0.0

    return float(
        np.dot(vec1, vec2) / (norma_1 * norma_2)
    )


def carregar_documentos():

    documentos = []

    for nome_arquivo in ARQUIVOS:

        caminho = os.path.join(
            PASTA_MARKDOWN,
            nome_arquivo
        )

        with open(
            caminho,
            "r",
            encoding="utf-8"
        ) as arquivo:

            texto = arquivo.read()

        documentos.append({
            "arquivo": nome_arquivo,
            "texto": texto
        })

    return documentos


def separar_linhas(texto):

    linhas = []

    for linha in texto.splitlines():

        linha = linha.strip()

        if linha:
            linhas.append(linha)

    return linhas


def separar_paragrafos(texto):

    paragrafos = re.split(
        r"\n\s*\n",
        texto
    )

    return [
        paragrafo.strip()
        for paragrafo in paragrafos
        if paragrafo.strip()
    ]


def separar_capitulos(texto):

    partes = re.split(
        r"(?=^#{1,6}\s+)",
        texto,
        flags=re.MULTILINE
    )

    return [
        parte.strip()
        for parte in partes
        if parte.strip()
    ]


def criar_trechos(documentos, tipo):

    trechos = []

    for documento in documentos:

        if tipo == "linha":
            partes = separar_linhas(
                documento["texto"]
            )

        elif tipo == "paragrafo":
            partes = separar_paragrafos(
                documento["texto"]
            )

        elif tipo == "capitulo":
            partes = separar_capitulos(
                documento["texto"]
            )

        else:
            raise ValueError(
                "Tipo deve ser linha, paragrafo ou capitulo."
            )

        for parte in partes:

            trechos.append({
                "arquivo": documento["arquivo"],
                "texto": parte
            })

    return trechos


def buscar(query, tipo):

    documentos = carregar_documentos()

    trechos = criar_trechos(
        documentos,
        tipo
    )

    textos = [
        trecho["texto"]
        for trecho in trechos
    ]

    print(
        f"\nGerando embeddings de "
        f"{len(textos)} trechos..."
    )

    embeddings = gerar_embeddings(textos)

    embedding_query = gerar_embeddings(
        [query]
    )[0]

    resultados = []

    for trecho, embedding in zip(
        trechos,
        embeddings
    ):

        score = similaridade_cosseno(
            embedding_query,
            embedding
        )

        resultados.append({
            "arquivo": trecho["arquivo"],
            "texto": trecho["texto"],
            "score": score
        })

    resultados.sort(
        key=lambda resultado: resultado["score"],
        reverse=True
    )

    return resultados[:TOP_K]


def mostrar_resultados(
    resultados,
    tipo
):

    print("\n" + "=" * 70)
    print(f"BUSCA POR {tipo.upper()}")
    print("=" * 70)

    for i, resultado in enumerate(
        resultados,
        start=1
    ):

        print(
            f"\nTOP {i}"
        )

        print(
            f"Arquivo: {resultado['arquivo']}"
        )

        print(
            f"Score: {resultado['score']:.4f}"
        )

        print(
            f"Trecho:\n{resultado['texto']}"
        )


if __name__ == "__main__":

    print("=" * 70)
    print("BUSCA SEMÂNTICA")
    print("=" * 70)

    print(f"\nQuery: {QUERY}")

    for tipo in [
        "linha",
        "paragrafo",
        "capitulo"
    ]:

        resultados = buscar(
            QUERY,
            tipo
        )

        mostrar_resultados(
            resultados,
            tipo
        )