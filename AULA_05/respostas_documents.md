## EXERCÍCIO 1 — DOCUMENTS

# Lista completa de Document

Foi criada uma lista contendo 5 objetos Document, cada um com seu page_content e seus respectivos metadados. Os conteúdos utilizados abordam diferentes temas, como embeddings, chunking, RAG e tokenização.

# Print de page_content e metadata

Foi utilizado um loop for para percorrer a lista de documentos e exibir, para cada Document, o page_content e o metadata.

O resultado no terminal apresentou os 5 documentos, mostrando individualmente seu conteúdo e seus respectivos metadados.

# Resultado de len(documentos)

O resultado foi: Quantidade de documentos: 5
lista criada possuindo 5 objetos Document.

# RESPOSTAS

# 1. Que tipos de dado são aceitos dentro de metadata?

Nos testes realizados, foram utilizados valores simples, listas e dicionários aninhados dentro do metadata.

- Lista: `"tags": ["RAG", "LLM", "embeddings"]`
- Dicionário aninhado: `"informacoes": {"aula": 5, "nivel": "intermediario"}`

Em ambos os casos, o Document foi criado normalmente e os valores foram armazenados no metadata.
Portanto, embora sejam aceitos diferentes tipos de valores, ao utilizá-lo em vector stores e filtros é importante considerar quais metadados são compatíveis com o sistema de filtragem escolhido.

# 2. O que acontece se você criar um Document sem passar metadata?

O metadata não é obrigatório na criação de um Document. Quando não é informado, o Document é criado normalmente e, por padrão, o metadata recebe um dicionário vazio ({}).

Resultado do teste: page_content: Documento criado sem informar metadados.
metadata: {}

Portanto, é possível criar um Document informando apenas o page_content.