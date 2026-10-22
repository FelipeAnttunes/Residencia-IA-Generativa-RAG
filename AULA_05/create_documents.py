from langchain_core.documents import Document

# Pegando o conteúdo dos arquivos e criando documentos com metadados
documentos = [
    Document(
        page_content="Embeddings são representações vetoriais densas de texto.",
        metadata={
            "fonte": "arquivo_01.md",
            "pagina": 1,
            "tipo": "teoria",
            "tema": "embeddings",
            "autor": "Luiz Felipe"
        }
    ),
    Document(
        page_content="Chunking divide documentos grandes em partes menores para facilitar o processamento.",
        metadata={
            "fonte": "arquivo_01.md",
            "pagina": 2,
            "tipo": "teoria",
            "tema": "chunking",
            "autor": "Luiz Felipe"
        }
    ),
    Document(
        page_content="RAG combina recuperação de informação com geração de texto utilizando modelos de linguagem.",
        metadata={
            "fonte": "arquivo_02.md",
            "pagina": 3,
            "tipo": "teoria",
            "tema": "RAG",
            "autor": "Luiz Felipe"
        }
    ),
    Document(
        page_content="A tokenização transforma o texto em unidades que podem ser processadas pelo modelo.",
        metadata={
            "fonte": "arquivo_02.md",
            "pagina": 4,
            "tipo": "teoria",
            "tema": "tokenização",
            "autor": "Luiz Felipe"
        }
    ),
    Document(
        page_content="Embeddings permitem representar textos em um espaço vetorial para comparar sua similaridade semântica.",
        metadata={
            "fonte": "arquivo_03.md",
            "pagina": 5,
            "tipo": "exemplo",
            "tema": "embeddings",
            "autor": "Luiz Felipe"
        }
    )
]
# Exibindo os documentos criados
print("=" * 20)
print("DOCUMENTS CRIADOS")
print("=" * 20)

# Exibindo os documentos criados
for indice, documento in enumerate(documentos, start=1):
    print(f"\nDocumento {indice}")
    print("-" * 20)
    print("page_content:")
    print(documento.page_content)
    print("\nmetadata:")
    print(documento.metadata)

print("\n" + "=" * 20)
print(f"Quantidade de documentos: {len(documentos)}")
print("=" * 20)


documento_lista = Document(
    page_content="Documento utilizado para testar uma lista nos metadados.",
    metadata={
        "fonte": "teste.md",
        "tags": ["RAG", "LLM", "embeddings"]
    }
)
print("\n" + "=" * 20)
print("TESTE - METADATA COM LISTA")
print("=" * 20)
print(documento_lista)

# Criando um documento com um dicionário
documento_aninhado = Document(
    page_content="Documento utilizado para testar um dicionário aninhado nos metadados.",
    metadata={
        "fonte": "teste.md",
        "informacoes": {
            "aula": 5,
            "nivel": "intermediario"
        }
    }
)
print("\n" + "=" * 20)
print("TESTE - METADATA COM DICIONÁRIO ANINHADO")
print("=" * 20)
print(documento_aninhado)

# Criando um documento sem informar metadados
documento_sem_metadata = Document(
    page_content="Documento criado sem informar metadados."
)
print("\n" + "=" * 20)
print("TESTE - DOCUMENT SEM METADATA")
print("=" * 20)
print("page_content:", documento_sem_metadata.page_content)
print("metadata:", documento_sem_metadata.metadata)