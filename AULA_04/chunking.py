from pathlib import Path
import json
import re
from langchain_text_splitters import ( CharacterTextSplitter,RecursiveCharacterTextSplitter,
                                      MarkdownHeaderTextSplitter,)


DOCUMENTOS = Path("../AULA_02/markdown")
RESULTADOS = Path("resultados")

def carregar_documentos():
    return [
        {
            "arquivo": arquivo.name,
            "texto": arquivo.read_text(encoding="utf-8")
        }
        for arquivo in sorted(DOCUMENTOS.glob("*.md"))
    ]

def aplicar_splitter(documentos, splitter):

    resultado = []

    for documento in documentos:

        chunks = splitter.split_text(
            documento["texto"]
        )
        resultado.append({
            "arquivo": documento["arquivo"],
            "chunks": chunks
        })
    return resultado

def chunk_fixo(documentos, tamanho, overlap):

    splitter = CharacterTextSplitter(
        separator="",
        chunk_size=tamanho,
        chunk_overlap=overlap,
        length_function=len
    )
    return aplicar_splitter(documentos, splitter)

def chunk_paragrafo(documentos):

    resultado = []

    for documento in documentos:

        chunks = [
            p.strip()
            for p in re.split(
                r"\n\s*\n",
                documento["texto"]
            )
            if p.strip()
        ]
        resultado.append({
            "arquivo": documento["arquivo"],
            "chunks": chunks
        })
    return resultado

def chunk_sentenca(documentos):

    resultado = []

    for documento in documentos:

        sentencas = re.split(
            r"(?<=[.!?])\s+",
            documento["texto"].strip()
        )
        chunks = [
            " ".join(sentencas[i:i + 3])
            for i in range(0, len(sentencas), 3)
            if sentencas[i:i + 3]
        ]
        resultado.append({
            "arquivo": documento["arquivo"],
            "chunks": chunks
        })
    return resultado

def chunk_recursivo(documentos):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=0,
        length_function=len,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )
    return aplicar_splitter(documentos, splitter)

def chunk_markdown(documentos):

    splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("#", "H1"),
            ("##", "H2"),
            ("###", "H3")
        ],
        strip_headers=False
    )
    resultado = []

    for documento in documentos:

        chunks = [
            item.page_content
            for item in splitter.split_text(
                documento["texto"]
            )
            if item.page_content.strip()
        ]

        resultado.append({
            "arquivo": documento["arquivo"],
            "chunks": chunks
        })
    return resultado

def salvar(grupo, estrategia, configuracao, documentos):

    pasta = RESULTADOS / f"grupo_{grupo:02d}"

    pasta.mkdir(
        parents=True,
        exist_ok=True
    )
    metadata = []
    contador = 1

    for documento in documentos:

        for chunk in documento["chunks"]:

            arquivo = pasta / f"chunk_{contador:04d}.txt"

            arquivo.write_text(
                chunk,
                encoding="utf-8"
            )
            metadata.append({
                "chunk_id": contador,
                "arquivo_origem": documento["arquivo"],
                "estrategia": estrategia,
                "configuracao": configuracao,
                "tamanho": len(chunk)
            })
            contador += 1

    (pasta / "metadata.json").write_text(
        json.dumps(
            metadata,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )
    return metadata

def analisar_resultado(
    grupo,
    estrategia,
    configuracao,
    metadata
):
    quantidade = len(metadata)

    if quantidade == 0:
        media = 0
    else:
        media = sum(
            item["tamanho"]
            for item in metadata
        ) / quantidade

    analises = {
        1: {
            "efeito": "Alta fragmentação",
            "vantagem": "Alta especificidade",
            "limitacao": "Pode cortar ideias ou frases",
            "quando": "Buscas muito específicas"
        },
        2: {
            "efeito": "Fragmentação moderada",
            "vantagem": "Bom equilíbrio entre tamanho e precisão",
            "limitacao": "Pode dividir uma ideia entre chunks",
            "quando": "Uso geral"
        },
        3: {
            "efeito": "Maior preservação de contexto",
            "vantagem": "Mais informação por chunk",
            "limitacao": "Pode trazer informação desnecessária",
            "quando": "Consultas que precisam de contexto"
        },
        4: {
            "efeito": "Baixa fragmentação",
            "vantagem": "Grande quantidade de contexto",
            "limitacao": "Pode reduzir a precisão da recuperação",
            "quando": "Quando contexto amplo é importante"
        },
        5: {
            "efeito": "Sobreposição leve",
            "vantagem": "Ajuda a preservar continuidade",
            "limitacao": "Gera mais chunks e redundância",
            "quando": "Quando pequenas perdas de contexto são relevantes"
        },
        6: {
            "efeito": "Sobreposição pesada",
            "vantagem": "Maior preservação de contexto",
            "limitacao": "Maior redundância e processamento",
            "quando": "Quando preservar contexto é prioridade"
        },
        7: {
            "efeito": "Respeita a estrutura dos parágrafos",
            "vantagem": "Preserva ideias naturalmente agrupadas",
            "limitacao": "Tamanho dos chunks varia",
            "quando": "Textos organizados em parágrafos"
        },
        8: {
            "efeito": "Agrupamento de sentenças",
            "vantagem": "Boa granularidade semântica",
            "limitacao": "Pode separar contextos maiores",
            "quando": "Textos explicativos e narrativos"
        },
        9: {
            "efeito": "Divisão hierárquica",
            "vantagem": "Equilibra contexto e fragmentação",
            "limitacao": "Resultado depende dos separadores",
            "quando": "Documentos variados"
        },
        10: {
            "efeito": "Preserva estrutura semântica",
            "vantagem": "Mantém as seções do documento",
            "limitacao": "Pode gerar chunks grandes",
            "quando": "Documentos Markdown estruturados"
        }
    }
    analise = analises[grupo]

    return {
        "grupo": grupo,
        "estrategia": estrategia,
        "configuracao": configuracao,
        "quantidade": quantidade,
        "media": media,
        **analise
    }

def mostrar_tabela(resultados):

    print("\n")
    print("=" * 180)
    print("TABELA COMPARATIVA DAS ESTRATÉGIAS DE USO")
    print("=" * 180)

    cabecalho = (
        f"{'Grupo':<7}"
        f"{'Estratégia':<15}"
        f"{'Chunks':<9}"
        f"{'Média':<10}"
        f"{'Principal efeito':<32}"
        f"{'Vantagem':<35}"
        f"{'Limitação':<38}"
        f"{'Quando utilizar'}"
    )

    print(cabecalho)
    print("-" * 180)

    for resultado in resultados:

        print(
            f"{resultado['grupo']:<7}"
            f"{resultado['estrategia']:<15}"
            f"{resultado['quantidade']:<9}"
            f"{resultado['media']:<10.1f}"
            f"{resultado['efeito']:<32}"
            f"{resultado['vantagem']:<35}"
            f"{resultado['limitacao']:<38}"
            f"{resultado['quando']}"
        )

    print("=" * 180)

def salvar_resumo(resultados):

    arquivo = RESULTADOS / "resumo_experimento.json"

    arquivo.write_text(
        json.dumps(
            resultados,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    print(
        f"\nResumo salvo em: {arquivo}"
    )

def main():

    documentos = carregar_documentos()

    print("=" * 70)
    print("EXPERIMENTO DE USO")
    print("=" * 70)

    print(
        f"\nDocumentos carregados: "
        f"{len(documentos)}"
    )

    estrategias = [
        (
            1,
            "Fixo",
            "200 caracteres, sem overlap",
            lambda: chunk_fixo(documentos, 200, 0)
        ),
        (
            2,
            "Fixo",
            "500 caracteres, sem overlap",
            lambda: chunk_fixo(documentos, 500, 0)
        ),
        (
            3,
            "Fixo",
            "1000 caracteres, sem overlap",
            lambda: chunk_fixo(documentos, 1000, 0)
        ),
        (
            4,
            "Fixo",
            "2000 caracteres, sem overlap",
            lambda: chunk_fixo(documentos, 2000, 0)
        ),
        (
            5,
            "Fixo",
            "500 caracteres, overlap 50 (10%)",
            lambda: chunk_fixo(documentos, 500, 50)
        ),
        (
            6,
            "Fixo",
            "500 caracteres, overlap 200 (40%)",
            lambda: chunk_fixo(documentos, 500, 200)
        ),
        (
            7,
            "Parágrafo",
            "Um parágrafo por chunk",
            lambda: chunk_paragrafo(documentos)
        ),
        (
            8,
            "Sentença",
            "Agrupamento de 3 sentenças",
            lambda: chunk_sentenca(documentos)
        ),
        (
            9,
            "Recursivo",
            "Separadores hierárquicos",
            lambda: chunk_recursivo(documentos)
        ),
        (
            10,
            "Markdown",
            "Seções por heading",
            lambda: chunk_markdown(documentos)
        )
    ]

    RESULTADOS.mkdir(
        exist_ok=True
    )

    resultados = []

    for grupo, estrategia, configuracao, funcao in estrategias:

        chunks = funcao()

        metadata = salvar(
            grupo,
            estrategia,
            configuracao,
            chunks
        )
        resultado = analisar_resultado(
            grupo,
            estrategia,
            configuracao,
            metadata
        )
        resultados.append(resultado)

        print(
            f"Grupo {grupo:02d}: "
            f"{resultado['quantidade']} chunks"
        )

    mostrar_tabela(resultados)

    salvar_resumo(resultados)


if __name__ == "__main__":
    main()