# Aula 05 - Documents, Metadados e Busca Vetorial com LangChain

Nesta aula foram explorados conceitos relacionados à estrutura `Document` do LangChain, metadados e preparação dos chunks para busca semântica.

O objetivo foi compreender como os chunks produzidos na Aula 04 ( nesse contexto ) podem ser representados no formato padrão utilizado pelo ecossistema LangChain e como os metadados podem ser utilizados para identificar, filtrar, rastrear e recuperar informações.

## Conteúdos trabalhados

- Estrutura `Document`
- `page_content`
- `metadata`
- Schema de metadados
- Identificação da fonte
- Rastreabilidade dos chunks
- `chunk_index`
- Estratégias de chunking
- `chunk_size`
- `chunk_overlap`
- Busca semântica
- Filtros por metadados
- Vector Stores
- Embeddings e indexação

## Documents

O `Document` é uma estrutura padrão do LangChain utilizada para representar um conteúdo juntamente com seus metadados.

Sua estrutura possui dois elementos principais:

- `page_content`: conteúdo textual do documento ou chunk.
- `metadata`: informações adicionais relacionadas ao conteúdo.

Os metadados podem armazenar informações como fonte, posição, tema, estratégia de chunking e outras características úteis para a recuperação das informações.

O `Document` não armazena o embedding. A geração e o armazenamento dos vetores são responsabilidades das etapas de embedding e vector store.

## Metadados

Os metadados permitem adicionar contexto aos chunks e são importantes para as etapas de recuperação de informação.

Eles podem ser utilizados para:

- Identificar a origem de um conteúdo.
- Filtrar documentos durante uma busca.
- Rastrear a posição de um chunk.
- Identificar a estratégia utilizada no chunking.
- Associar o conteúdo a um determinado tema.
- Identificar o tipo de conteúdo.
- Recuperar informações relacionadas ao contexto original.

A definição do schema de metadados deve ser feita antes da indexação, pois essas informações serão utilizadas posteriormente durante a busca e recuperação dos documentos.

## Schema de Metadados

O schema define quais informações serão armazenadas junto de cada chunk.

Entre os principais campos estão:

- `fonte`: identifica o arquivo de origem.
- `documento_id`: identifica o documento.
- `chunk_index`: identifica a posição do chunk dentro do documento.
- `estrategia`: registra a estratégia de chunking utilizada.
- `chunk_size`: registra o tamanho configurado para o chunk.
- `chunk_overlap`: registra a sobreposição utilizada.
- `n_caracteres`: registra o tamanho real do conteúdo.

Também podem ser adicionados campos próprios, como tema, tipo de conteúdo e origem do chunk, permitindo enriquecer a recuperação e a análise dos dados.

## Relação com RAG

Os `Documents` e seus metadados fazem parte da estrutura utilizada no pipeline de RAG.

De forma simplificada, o processo pode ser representado como:

`Document → Embedding → Vector Store → Retrieval → Geração da resposta`

Os metadados acompanham os documentos durante esse processo e podem ser utilizados para filtrar os resultados recuperados e identificar a origem das informações utilizadas na resposta.

## Vector Stores

Vector Stores são estruturas utilizadas para armazenar embeddings e permitir a recuperação de conteúdos semanticamente semelhantes.

Durante a busca, o embedding da consulta pode ser comparado aos embeddings armazenados para encontrar os chunks mais relevantes.

Além da similaridade semântica, os metadados podem ser utilizados como critérios adicionais de filtragem.

## Tecnologias utilizadas

- Python
- LangChain
- LangChain Core
- LangChain Text Splitters
- Hugging Face
- Sentence Transformers
- Embeddings
- Vector Stores

## Conceito principal

A principal ideia da aula é compreender que um chunk não é apenas um trecho de texto.

Ao representá-lo como um `Document`, o conteúdo passa a carregar também metadados que permitem identificar sua origem, contexto e características.

Essa estrutura facilita a integração entre documentos, embeddings, vector stores e retrievers, formando a base para sistemas de busca semântica e aplicações RAG.

## Objetivo da aula

Compreender a estrutura `Document` do LangChain e a importância dos metadados na organização, filtragem, rastreabilidade e recuperação de informações, preparando os chunks produzidos anteriormente para as próximas etapas do pipeline de busca vetorial e RAG.