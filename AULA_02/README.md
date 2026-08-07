# Aula 02 – Conversão de PDFs e Extração de Metadados com Structured Outputs

## Sobre o projeto

Esta atividade faz parte da **Residência em IA Generativa & RAG**, promovida pela **PUC-Rio**, **Instituto ECOA** e **SERRATEC**.

O projeto implementa um pipeline de processamento de documentos que automatiza duas etapas fundamentais para aplicações de Inteligência Artificial e Retrieval-Augmented Generation (RAG):

1. Conversão de documentos PDF para Markdown utilizando a biblioteca **Docling**;
2. Extração automática de metadados por meio de um **Large Language Model (LLM)** utilizando **Structured Outputs**, gerando arquivos JSON estruturados.

---

## Objetivos

- Converter documentos PDF para Markdown;
- Automatizar o processamento de múltiplos documentos;
- Extrair metadados estruturados utilizando um LLM;
- Gerar arquivos JSON para cada documento processado;
- Preparar documentos para futuras aplicações de IA Generativa e RAG.

---

## ⚙️ Pipeline da aplicação

```text
              PDFs
                │
                ▼
      pdf_converter.py
        (Docling)
                │
                ▼
      Arquivos Markdown
                │
                ▼
   extract_metadata.py
(OpenRouter + Structured Outputs)
                │
                ▼
      Arquivos JSON
```

---

## Tecnologias utilizadas

- Python 3
- Docling
- OpenAI SDK
- OpenRouter
- Structured Outputs (JSON Schema)
- JSON
- pathlib
- python-dotenv
- VS Code
- Jupyter Notebook

---

## Estrutura do projeto

```text
AULA_02/
│
├── pdfs/
│   ├── bioetica_e_ia.pdf
│   ├── escrita_academica_ia.pdf
│   └── twitter_algoritmo.pdf
│
├── markdown/
│   ├── bioetica_e_ia.md
│   ├── escrita_academica_ia.md
│   └── twitter_algoritmo.md
│
├── json/
│   ├── bioetica_e_ia.json
│   ├── escrita_academica_ia.json
│   └── twitter_algoritmo.json
│
├── pdf_converter.py
├── metadata_extractor.py
├── .env
└── README.md
```

---

## Como funciona

### 1. Conversão dos documentos

O script `pdf_converter.py` percorre automaticamente todos os arquivos presentes na pasta `pdfs/`.

Cada documento é convertido para o formato **Markdown** utilizando a biblioteca **Docling** e salvo na pasta `markdown/`.

---

### 2. Extração dos metadados

O script `extract_metadata.py` lê automaticamente todos os arquivos Markdown gerados e envia seu conteúdo para um modelo hospedado na **OpenRouter**.

Utilizando **Structured Outputs**, o modelo retorna os metadados em formato JSON estruturado.

São extraídos os seguintes campos:

- Título
- Autores
- Ano de publicação
- Resumo
- Palavras-chave

Caso alguma informação não esteja presente no documento, o campo correspondente recebe `null`.

---

## Exemplo de saída

```json
{
  "titulo": "Inteligência Artificial na Bioética",
  "autores": [
    "Maria Silva",
    "João Souza"
  ],
  "ano": 2024,
  "resumo": "O artigo apresenta...",
  "palavras_chave": [
    "IA",
    "Bioética",
    "Ética"
  ]
}
```

Os arquivos JSON são salvos automaticamente na pasta:

```text
json/
```

Exemplo:

```text
bioetica_e_ia.json
escrita_academica_ia.json
twitter_algoritmo.json
```

---

## Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/FelipeAnttunes/Residencia-IA-Generativa-RAG.git
```

### 2. Acesse a pasta do projeto

```bash
cd Residencia-IA-Generativa-RAG
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure o arquivo `.env`

```env
OPENAI_API_KEY=sua_chave

OPENAI_BASE_URL=https://openrouter.ai/api/v1

OPENAI_MODEL=openai/gpt-4.1-mini
```

### 5. Adicione os arquivos PDF

Coloque os documentos na pasta:

```text
AULA_02/pdfs/
```

### 6. Execute a conversão

```bash
python AULA_02/pdf_converter.py
```

### 7. Execute a extração dos metadados

```bash
python AULA_02/extract_metadata.py
```

Ao final da execução serão gerados automaticamente:

- Arquivos Markdown na pasta `markdown`;
- Arquivos JSON na pasta `json`.

---

## Conceitos praticados

Durante esta atividade foram explorados conceitos como:

- Conversão de documentos PDF para Markdown;
- Manipulação de arquivos em Python;
- Automação de processamento de documentos;
- Engenharia de Prompt;
- Structured Outputs;
- JSON Schema;
- Consumo de APIs de LLMs;
- Preparação de documentos para pipelines RAG.

---

## Referências

- Docling: https://docling-project.github.io/docling/
- OpenRouter – Structured Outputs: https://openrouter.ai/docs/guides/features/structured-outputs
- Groq – Structured Outputs: https://console.groq.com/docs/structured-outputs
- JSON (Snowflake): https://www.snowflake.com/pt_br/fundamentals/what-is-json/

---

## Autor

**Luiz Felipe Antunes**

Residência em IA Generativa & RAG

PUC-Rio • Instituto ECOA • SERRATEC