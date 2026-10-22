# AULA 04 — Estratégias de Chunking

## Objetivo

Nesta aula foram testadas diferentes estratégias de chunking, técnica utilizada para dividir documentos maiores em partes menores antes da geração de embeddings e da realização de buscas semânticas.

O objetivo é comparar como diferentes tamanhos, níveis de overlap e formas de segmentação alteram a quantidade, o tamanho e a estrutura dos chunks gerados.

---

## Estrutura

    AULA_04/
    ├── chunking.py
    ├── resultados/
    │   ├── grupo_01/
    │   ├── grupo_02/
    │   ├── grupo_03/
    │   ├── grupo_04/
    │   ├── grupo_05/
    │   ├── grupo_06/
    │   ├── grupo_07/
    │   ├── grupo_08/
    │   ├── grupo_09/
    │   ├── grupo_10/
    │   └── resumo_experimento.json
    └── README.md

Os documentos utilizados são consumidos diretamente da pasta:

    AULA_02/markdown/

Os resultados de cada estratégia são armazenados separadamente na pasta `resultados/`.

Cada grupo contém os chunks gerados e um arquivo `metadata.json` com informações sobre os fragmentos produzidos.

O arquivo `resumo_experimento.json` armazena os resultados consolidados da análise realizada pelo programa.

---

## Estratégias utilizadas

O experimento segue as dez configurações definidas:

| Grupo | Estratégia | Variável isolada | Chunks gerados |
| ----: | ------------------------------------ | ----------------------- | -------------: |
| 1 | Fixo, 200 caracteres, sem overlap | tamanho (extremo baixo) | 742 |
| 2 | Fixo, 500, sem overlap | tamanho | 298 |
| 3 | Fixo, 1000, sem overlap | tamanho | 150 |
| 4 | Fixo, 2000, sem overlap | tamanho (extremo alto) | 76 |
| 5 | Fixo, 500, overlap 50 (10%) | overlap leve | 330 |
| 6 | Fixo, 500, overlap 200 (40%) | overlap pesado | 494 |
| 7 | Por parágrafo | estrutura natural | 447 |
| 8 | Por sentença, agrupando 3 | estrutura natural | 378 |
| 9 | Recursivo (separadores hierárquicos) | estratégia composta | 211 |
| 10 | Por seção / heading do Markdown | estrutura semântica | 67 |

Os valores de quantidade de chunks foram obtidos durante a execução do experimento sobre os três documentos utilizados na atividade.

---

## Análise dos resultados

Além de gerar os chunks individuais, o script realiza automaticamente uma análise comparativa das dez estratégias.

Para cada grupo são analisados:

- quantidade de chunks;
- média de caracteres por chunk;
- principal efeito da estratégia;
- vantagem;
- limitação;
- situação em que a estratégia pode ser utilizada.

O resultado consolidado também é armazenado em:

    resultados/resumo_experimento.json

Dessa forma, os resultados podem ser analisados sem a necessidade de abrir manualmente todos os arquivos de chunks.

---

## Principais observações

### Tamanho dos chunks

Os grupos 1 a 4 demonstram o impacto do tamanho dos chunks:

    200 caracteres  → 742 chunks
    500 caracteres  → 298 chunks
    1000 caracteres → 150 chunks
    2000 caracteres → 76 chunks

Quanto menor o tamanho do chunk, maior é a fragmentação dos documentos e, consequentemente, maior a quantidade de chunks gerados.

O aumento do tamanho do chunk reduz a quantidade de fragmentos, mas faz com que cada fragmento contenha uma quantidade maior de informação.

### Overlap

Nos grupos 5 e 6 foi mantido o tamanho de 500 caracteres e alterado apenas o overlap:

    500 + overlap 0   → 298 chunks
    500 + overlap 50  → 330 chunks
    500 + overlap 200 → 494 chunks

O overlap permite que parte do conteúdo de um chunk seja repetida no chunk seguinte.

Essa sobreposição pode ajudar a preservar o contexto entre fragmentos, principalmente quando uma informação importante está próxima da divisão entre dois chunks.

Por outro lado, o aumento do overlap gera mais conteúdo repetido, aumentando a quantidade de chunks e o volume de processamento.

### Estratégias estruturais

Os grupos 7 a 10 utilizam características da estrutura dos documentos para realizar a segmentação.

Foram utilizadas:

- divisão por parágrafo;
- agrupamento de três sentenças;
- divisão recursiva utilizando separadores hierárquicos;
- divisão por headings do Markdown.

Nessas estratégias, a quantidade de chunks depende da organização e da estrutura natural dos documentos.

---

## Comparação das estratégias

| Estratégia | Principal efeito | Vantagem | Limitação | Quando utilizar |
|---|---|---|---|---|
| Fixo 200 | Alta fragmentação | Alta especificidade | Pode cortar ideias ou frases | Buscas muito específicas |
| Fixo 500 | Fragmentação moderada | Bom equilíbrio entre tamanho e precisão | Pode dividir uma ideia entre chunks | Uso geral |
| Fixo 1000 | Maior preservação de contexto | Mais informação por chunk | Pode trazer informação desnecessária | Consultas que precisam de contexto |
| Fixo 2000 | Baixa fragmentação | Grande quantidade de contexto | Pode reduzir a precisão da recuperação | Quando contexto amplo é importante |
| Fixo 500 + overlap 50 | Sobreposição leve | Ajuda a preservar continuidade | Gera mais chunks e redundância | Quando pequenas perdas de contexto são relevantes |
| Fixo 500 + overlap 200 | Sobreposição pesada | Maior preservação de contexto | Maior redundância e processamento | Quando preservar contexto é prioridade |
| Parágrafo | Respeita a estrutura dos parágrafos | Preserva ideias naturalmente agrupadas | Tamanho dos chunks varia | Textos organizados em parágrafos |
| 3 sentenças | Agrupamento de sentenças | Boa granularidade semântica | Pode separar contextos maiores | Textos explicativos e narrativos |
| Recursivo | Divisão hierárquica | Equilibra contexto e fragmentação | Resultado depende dos separadores | Documentos variados |
| Markdown / Heading | Preserva estrutura semântica | Mantém as seções do documento | Pode gerar chunks grandes | Documentos Markdown estruturados |

---

## Conceitos

### Chunking

Processo de dividir documentos maiores em fragmentos menores para facilitar etapas posteriores de processamento, como geração de embeddings e recuperação de informação.

### Chunk

É cada fragmento resultante do processo de chunking.

Cada chunk pode posteriormente ser transformado em um embedding e utilizado em mecanismos de busca semântica.

### Chunk Size

Define o tamanho máximo dos chunks nas estratégias que utilizam divisão por tamanho, como os grupos de tamanho fixo.

### Overlap

Quantidade de conteúdo compartilhada entre chunks consecutivos.

Um overlap maior aumenta a continuidade do contexto entre os fragmentos, mas também gera mais conteúdo repetido.

### Busca Semântica

Após a etapa de chunking, os fragmentos podem ser transformados em embeddings e comparados semanticamente com uma consulta para recuperar os trechos mais relevantes.

---

## Tecnologias

- Python
- LangChain Text Splitters
- Markdown
- JSON

Principais componentes utilizados:

- `CharacterTextSplitter`
- `RecursiveCharacterTextSplitter`
- `MarkdownHeaderTextSplitter`

---

## Execução

Com o ambiente virtual ativado, executar:

    python chunking.py

O programa:

1. Carrega os documentos Markdown da AULA_02;
2. Executa as dez estratégias de chunking;
3. Salva os chunks separados por grupo;
4. Gera os arquivos `metadata.json`;
5. Calcula as métricas de cada estratégia;
6. Exibe a análise comparativa no terminal;
7. Salva o resumo em `resumo_experimento.json`.

Exemplo da saída:

    Documentos carregados: 3

    Grupo 01: 742 chunks
    Grupo 02: 298 chunks
    Grupo 03: 150 chunks
    Grupo 04: 76 chunks
    Grupo 05: 330 chunks
    Grupo 06: 494 chunks
    Grupo 07: 447 chunks
    Grupo 08: 378 chunks
    Grupo 09: 211 chunks
    Grupo 10: 67 chunks

Após a execução, o programa também apresenta a tabela comparativa das estratégias, contendo quantidade de chunks, média de caracteres, principal efeito, vantagem, limitação e quando utilizar cada estratégia.

---

## Conclusão

O experimento mostrou que a estratégia de chunking influencia diretamente a fragmentação dos documentos, a quantidade de chunks e a quantidade de contexto presente em cada fragmento.

Os grupos com chunks menores apresentaram maior quantidade de fragmentos, enquanto o aumento do tamanho dos chunks reduziu essa quantidade.

Nos testes com overlap, o aumento da sobreposição também aumentou a quantidade de chunks, devido à repetição de parte do conteúdo entre fragmentos consecutivos.

As estratégias estruturais apresentaram comportamentos diferentes porque utilizam características naturais dos documentos, como parágrafos, sentenças e headings.

A quantidade de chunks, entretanto, não determina isoladamente qual estratégia é melhor. A qualidade da estratégia precisa ser avaliada também pela capacidade de recuperar trechos relevantes e com contexto suficiente para uma determinada consulta.

A próxima etapa consiste em utilizar esses diferentes conjuntos de chunks em uma busca semântica, permitindo comparar a qualidade dos resultados recuperados e avaliar o impacto de cada estratégia no processo de recuperação de informação.