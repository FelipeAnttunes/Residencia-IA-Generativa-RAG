# Desafio — Busca Semântica Manual

## Sobre o desafio

Este desafio implementa uma **busca semântica manual utilizando embeddings**, com o objetivo de comparar diferentes estratégias de fragmentação de documentos e analisar a qualidade dos resultados recuperados.

Os documentos utilizados são arquivos Markdown gerados na **AULA_02** a partir dos PDFs processados.

Neste exercício, os documentos são divididos em três níveis:

* **Linha**
* **Parágrafo**
* **Capítulo**

Para cada estratégia, são gerados embeddings dos trechos e calculada a **Similaridade de Cosseno** entre cada trecho e o embedding da pergunta (*query*).

Ao final, são recuperados os **TOP 3 trechos mais similares** de cada estratégia.

Os resultados são posteriormente enviados para um LLM, que realiza uma análise comparativa entre as três estratégias.

---

## Objetivos

* Compreender o funcionamento de uma busca semântica.
* Trabalhar com embeddings.
* Comparar diferentes estratégias de *chunking*.
* Utilizar Similaridade de Cosseno para medir proximidade semântica.
* Recuperar os TOP 3 resultados mais relevantes.
* Analisar a diferença entre relevância, contexto e especificidade.
* Observar o impacto do tamanho dos trechos na recuperação.
* Introduzir a separação entre **recuperação** e **análise/geração com LLM**.
* Observar como controlar requisições e consumo de tokens em uma aplicação de IA.

---

## Estrutura do desafio

```text
DESAFIO_BUSCA_SEMANTICA/
│
├── busca_semantica.py
├── analisar_resultados.py
└── README.md
```

Os documentos utilizados ficam na pasta:

```text
AULA_02/
└── markdown/
    ├── bioetica_e_ia.md
    ├── escrita_academica_ia.md
    └── twitter_algoritmo.md
```

---

# 1. Busca Semântica

O arquivo `busca_semantica.py` implementa a etapa de recuperação dos documentos.

O fluxo utilizado é:

```text
Documentos Markdown
        ↓
Fragmentação
        ↓
Embeddings
        ↓
Embedding da query
        ↓
Similaridade de Cosseno
        ↓
Ordenação por score
        ↓
TOP 3
```

## 1.1 Carregamento dos documentos

Os arquivos Markdown são carregados e armazenados juntamente com seus nomes.

A aplicação trabalha atualmente com três documentos:

```text
bioetica_e_ia.md
escrita_academica_ia.md
twitter_algoritmo.md
```

---

## 1.2 Estratégias de fragmentação

O código utiliza três estratégias diferentes.

### Linha

Cada linha não vazia do Markdown é considerada um trecho.

```python
def separar_linhas(texto):
```

Essa estratégia gera uma grande quantidade de trechos pequenos.

### Parágrafo

O texto é dividido considerando espaços entre blocos de texto.

```python
def separar_paragrafos(texto):
```

Os trechos são maiores que as linhas e normalmente apresentam mais contexto.

### Capítulo

O Markdown é dividido a partir dos títulos utilizando os níveis de cabeçalho:

```text
# Título
## Subtítulo
### Seção
```

Essa estratégia produz trechos maiores e mais contextualizados.

---

# 2. Geração de Embeddings

Depois da fragmentação, cada trecho é transformado em um vetor numérico utilizando o modelo de embeddings configurado no `.env`.

A aplicação também gera um embedding para a pergunta:

```text
"O que é autonomia e opacidade algorítmica?"
```

Dessa forma, tanto a pergunta quanto os documentos podem ser representados no mesmo espaço vetorial.

---

# 3. Similaridade de Cosseno

Para descobrir quais trechos são semanticamente mais próximos da pergunta, é calculada a **Similaridade de Cosseno**.

A ideia é comparar a direção dos vetores:

```text
Embedding da Query
        ↓
       ↙ ↘
      ↙   ↘
Trecho A  Trecho B
```

Quanto mais próximos os vetores estiverem, maior será o score de similaridade.

Os resultados são então ordenados do maior para o menor score.

---

# 4. TOP 3

Para cada estratégia, o sistema retorna os três trechos com maior similaridade:

```text
Linha
├── TOP 1
├── TOP 2
└── TOP 3

Parágrafo
├── TOP 1
├── TOP 2
└── TOP 3

Capítulo
├── TOP 1
├── TOP 2
└── TOP 3
```

Isso permite comparar como o tamanho do trecho influencia a recuperação semântica.

---

# 5. Processamento em lote dos embeddings

Um ponto importante da implementação é que os embeddings são gerados em **lote**.

Em vez de realizar uma requisição para cada trecho:

```python
for texto in textos:
    client.embeddings.create(...)
```

o código envia vários textos em uma única requisição:

```python
response = client.embeddings.create(
    model=os.getenv("EMBEDDING_MODEL"),
    input=textos
)
```

Por exemplo, se existirem 300 parágrafos, não é necessário realizar 300 requisições individuais.

Os 300 textos podem ser enviados como uma lista para a API, reduzindo a quantidade de chamadas realizadas.

Isso é importante para:

* reduzir overhead de requisições;
* melhorar eficiência;
* facilitar o controle de consumo;
* reduzir a complexidade da comunicação com a API.

É importante destacar que **processar em lote não elimina o consumo de tokens**. Os textos continuam sendo processados pelo modelo e o consumo depende da quantidade de conteúdo enviada.

---

# 6. Análise dos resultados com LLM

O segundo arquivo do desafio é:

```text
analisar_resultados.py
```

Ele utiliza os resultados recuperados pelo `busca_semantica.py`.

O fluxo é:

```text
Busca Semântica
      ↓
TOP 3 Linha
TOP 3 Parágrafo
TOP 3 Capítulo
      ↓
      LLM
      ↓
Análise comparativa
      ↓
Resultado final
```

A LLM recebe somente os **TOP 3 resultados de cada estratégia**, e não os documentos completos.

Isso evita enviar novamente todo o conteúdo dos documentos para o modelo.

---

## 6.1 O que a LLM analisa?

A análise considera:

* relevância;
* contexto;
* especificidade;
* fragmentação;
* quantidade de informação;
* adequação para uma aplicação real.

A análise também diferencia dois aspectos importantes:

### Recuperação

Avalia os scores de similaridade e a proximidade semântica entre a query e os trechos recuperados.

### Contexto

Avalia se o trecho possui informação suficiente para compreender e responder à pergunta.

Esses dois aspectos não são necessariamente equivalentes.

Um trecho pode apresentar um score elevado e ainda assim ser muito curto ou insuficiente para explicar o conceito.

---

# 7. Resultado do experimento

Para a query utilizada:

```text
O que é autonomia e opacidade algorítmica?
```

foram realizadas três buscas:

```text
507 trechos → Linha
447 trechos → Parágrafo
67 trechos → Capítulo
```

Cada estratégia retornou seu TOP 3.

Os resultados demonstraram uma diferença entre **similaridade numérica** e **quantidade de contexto recuperado**.

De maneira geral:

| Estratégia    | Característica                            |
| ------------- | ----------------------------------------- |
| **Linha**     | Mais fragmentada e com pouco contexto     |
| **Parágrafo** | Maior equilíbrio entre tamanho e contexto |
| **Capítulo**  | Maior contexto e abrangência              |

A conclusão final é feita pela análise dos resultados específicos da query e dos documentos utilizados no experimento, não como uma regra geral para qualquer sistema de busca semântica.

---

# 8. Recuperação × Geração

O desafio também permite observar uma separação importante em aplicações com LLM:

```text
                RECUPERAÇÃO
                     │
                     ▼
              Busca semântica
                     │
                     ▼
                   TOP-K
                     │
                     ▼
                 GERAÇÃO
                     │
                     ▼
                    LLM
```

A primeira etapa é responsável por **encontrar informações relevantes**.

A segunda etapa utiliza os resultados recuperados para **analisar ou gerar uma resposta**.

Essa separação é um dos fundamentos de arquiteturas **RAG (Retrieval-Augmented Generation)**.

Neste desafio, porém, a implementação ainda é uma busca vetorial manual, sem banco vetorial ou pipeline RAG completo.

---

# Tecnologias utilizadas

* Python
* NumPy
* OpenAI SDK
* OpenRouter
* python-dotenv
* Embeddings
* Similaridade de Cosseno
* LLM
* Markdown

---

# Configuração

As credenciais e modelos são definidos através de variáveis de ambiente.

Exemplo:

```env
OPENAI_API_KEY=sua_chave
OPENAI_BASE_URL=https://openrouter.ai/api/v1
OPENAI_MODEL=openai/gpt-4.1-mini
EMBEDDING_MODEL=openai/text-embedding-3-small
```

A chave da API não deve ser adicionada ao repositório.

O arquivo `.env` deve permanecer protegido pelo `.gitignore`.

---

# Execução

Dentro da pasta:

```text
AULA_03/DESAFIO_BUSCA_SEMANTICA
```

execute:

```bash
python busca_semantica.py
```

Para executar a análise dos resultados utilizando a LLM:

```bash
python analisar_resultados.py
```

O segundo arquivo executa as três estratégias de busca e envia os TOP 3 resultados para a LLM realizar a análise comparativa.

---

# Conclusão

Este desafio demonstra, de forma manual, o funcionamento básico de uma busca semântica utilizando embeddings.

A comparação entre linha, parágrafo e capítulo permite observar como a estratégia de fragmentação influencia diretamente a recuperação dos documentos.

O experimento também demonstra que **maior similaridade numérica não significa necessariamente melhor contexto**. Um trecho pode apresentar alto score e ainda ser insuficiente para responder adequadamente a uma pergunta.

Por fim, a utilização dos TOP 3 como entrada para uma LLM estabelece uma separação clara entre **recuperação de informação** e **análise/geração**, aproximando o exercício dos conceitos utilizados em sistemas RAG.
