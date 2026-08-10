import os
from dotenv import load_dotenv
from openai import OpenAI
from busca_semantica import buscar


load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)


QUERY = "O que é autonomia e opacidade algorítmica?"

def formatar_resultados(resultados):

    if not resultados:
        return "Nenhum resultado encontrado."

    partes = []

    for i, resultado in enumerate(resultados, start=1):

        partes.append(
            f"""
TOP {i}
Arquivo: {resultado["arquivo"]}
Score de similaridade: {resultado["score"]:.4f}

Trecho:
{resultado["texto"]}
"""
        )

    return "\n".join(partes)


def analisar_resultados(
    query,
    resultados_linha,
    resultados_paragrafo,
    resultados_capitulo
):

    resultados_linha_formatados = formatar_resultados(
        resultados_linha
    )

    resultados_paragrafo_formatados = formatar_resultados(
        resultados_paragrafo
    )

    resultados_capitulo_formatados = formatar_resultados(
        resultados_capitulo
    )

    prompt = f"""
    Você é um analista de sistemas de busca semântica.

    Analise os resultados recuperados para a seguinte pergunta:

    PERGUNTA:
    {query}

    Foram utilizadas três estratégias diferentes de
    fragmentação dos documentos:

    1. Linha
    2. Parágrafo
    3. Capítulo

    Cada estratégia retornou seus TOP 3 resultados
    utilizando similaridade de cosseno entre os
    embeddings da pergunta e dos trechos.

    Compare as três estratégias considerando:
    - relevância;
    - contexto;
    - especificidade;
    - fragmentação;
    - adequação para uma aplicação real.

    REGRAS:

    - Baseie sua análise SOMENTE nos resultados apresentados.
    - Não invente informações.
    - Não considere um trecho maior automaticamente melhor.
    - Considere o score de similaridade, mas não use o score
    como único critério.
    - Diferencie maior relevância ou completude de melhor
    estratégia para uma aplicação real.
    - A conclusão deve valer somente para esta query e estes
    documentos.
    - Seja objetivo e evite repetições.

    RESULTADOS POR LINHA
    ====================

    {resultados_linha_formatados}

    RESULTADOS POR PARÁGRAFO
    ========================

    {resultados_paragrafo_formatados}

    RESULTADOS POR CAPÍTULO
    =======================

    {resultados_capitulo_formatados}

    ESTRUTURA DA RESPOSTA
    =====================

    ### 1. Análise por estratégia

    Analise brevemente Linha, Parágrafo e Capítulo,
    considerando relevância, contexto e especificidade.

    ### 2. Comparação

    Compare as três estratégias separando dois aspectos:

    **Recuperação:**
    - Compare os scores de similaridade dos TOP 3
    resultados de cada estratégia.
    - Indique qual estratégia apresentou maior proximidade
    semântica com a query.

    **Contexto:**
    - Qual estratégia forneceu contexto suficiente para
    compreender a pergunta?
    - Qual foi mais fragmentada?
    - Qual foi mais ampla ou trouxe informação além
    do necessário?

    Não confunda maior score de similaridade com melhor
    contexto. São critérios diferentes.

    ### 3. Resultado final

    Com base nos scores de similaridade e na análise
    do conteúdo recuperado, indique qual estratégia
    apresentou o melhor resultado neste experimento.

    Explique brevemente o equilíbrio entre:

    - similaridade com a query;
    - contexto;
    - especificidade;
    - fragmentação;
    - excesso de informação.

    Se não houver uma estratégia claramente superior
    em todos os critérios, deixe isso explícito e
    explique o trade-off.

    A conclusão deve considerar somente esta query
    e estes documentos e deve ser curta, objetiva
    e completa. """

    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL"),
        messages=[
            {
                "role": "system",
                "content": (
                    "Você é um especialista em recuperação "
                    "de informação, embeddings e busca semântica."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=800
    )
    return response.choices[0].message.content


if __name__ == "__main__":

    print("=" * 70)
    print("ANÁLISE SEMÂNTICA DOS RESULTADOS")
    print("=" * 70)

    print(f"\nQuery: {QUERY}")

    resultados_linha = buscar(
        QUERY,
        "linha"
    )
    resultados_paragrafo = buscar(
        QUERY,
        "paragrafo"
    )
    resultados_capitulo = buscar(
        QUERY,
        "capitulo"
    )

    print("\nEnviando os TOP 3 de cada estratégia para a LLM...")

    analise = analisar_resultados(
        QUERY,
        resultados_linha,
        resultados_paragrafo,
        resultados_capitulo
    )

    print("\n" + "=" * 70)
    print("ANÁLISE DOS RESULTADOS")
    print("=" * 70)

    print(analise)