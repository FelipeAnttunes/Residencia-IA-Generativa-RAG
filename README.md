# Residência em Inteligência Artificial Generativa & RAG | PUC-Rio

Repositório dedicado aos estudos, exercícios, experimentos e projetos desenvolvidos durante a Residência em IA Generativa & RAG, uma formação realizada em parceria com PUC-Rio, Instituto ECOA e SERRATEC.

O objetivo deste repositório é documentar minha evolução prática no desenvolvimento de soluções utilizando Inteligência Artificial Generativa, LLMs e técnicas de RAG (Retrieval-Augmented Generation).

---

## Desenvolvedor

**Luiz Felipe Antunes**

Estudante de Big Data & Inteligência Analítica, com interesse em Inteligência Artificial, Engenharia de Dados e desenvolvimento de soluções baseadas em dados.


## Sobre o Repositório

Aqui serão registrados os aprendizados e projetos desenvolvidos ao longo da formação, incluindo:

-  Conteúdos e práticas das aulas
-  Exercícios de implementação
-  Anotações e estudos
-  Experimentos com LLMs e IA Generativa
-  Aplicações utilizando RAG
-  Projetos práticos desenvolvidos durante o programa

---

# Conteúdo 

## Aula 01 — Primeira integração com LLM via API

### O que foi desenvolvido

Primeira aplicação realizando uma chamada para um modelo de linguagem através de API.

Nesta etapa foram trabalhados:

- Configuração do ambiente Python
- Criação e utilização de ambiente virtual (`venv`)
- Configuração de variáveis de ambiente com `.env`
- Integração com API de modelos de IA
- Primeiros testes de comunicação com um LLM

### Tecnologias utilizadas

- Python
- OpenAI SDK
- OpenRouter API
- python-dotenv
- VS Code
- Git/GitHub

---

## Aula 02 — Conversão de PDFs e Extração de Metadados

### O que foi desenvolvido

Implementação de um pipeline para preparação de documentos utilizando IA Generativa.

Nesta etapa foram trabalhados:

- Conversão de documentos PDF para Markdown utilizando o Docling
- Processamento automático de múltiplos arquivos
- Extração estruturada de metadados com Structured Outputs
- Geração automática de arquivos JSON contendo informações dos documentos
- Organização do pipeline para aplicações futuras de RAG

### Tecnologias utilizadas

- Python
- Docling
- OpenAI SDK
- OpenRouter API
- Structured Outputs (JSON Schema)
- JSON
- python-dotenv

---

## AULA_03 - Embeddings e Similaridade Semântica

Nesta aula foram explorados conceitos de embeddings e comparação entre vetores, utilizando palavras e frases para analisar relações de proximidade semântica.

### Conteúdos trabalhados

- Geração de embeddings
- Representação de textos em vetores
- Distância Euclidiana
- Similaridade de Cosseno
- Distância de Cosseno
- Comparação entre embeddings
- Redução de dimensionalidade com PCA
- Visualização de embeddings em 3D

### Atividades

Foram gerados embeddings para diferentes termos e realizadas comparações utilizando Distância Euclidiana e Distância de Cosseno.

Também foi realizada uma visualização dos embeddings em um espaço tridimensional utilizando PCA, permitindo observar a distribuição dos termos e seus agrupamentos.

### Estrutura

```text
AULA_03/
├── embeddings.py
├── embeddings_distancia.py
├── grafico_embeddings_3d.py
└── README.md

---

# Objetivos da Residência

Durante o programa serão explorados conceitos e tecnologias como:

- Inteligência Artificial Generativa
- Large Language Models (LLMs)
- Engenharia de Prompt
- Retrieval-Augmented Generation (RAG)
- Embeddings
- Bancos de dados vetoriais
- LangChain
- LangGraph
- Agentes de IA
- Integração de APIs de Inteligência Artificial

---

# Status

 Em andamento

Este repositório será atualizado conforme o avanço da residência e desenvolvimento dos projetos.

---

# Observações

Este repositório possui finalidade educacional e representa minha evolução prática durante a Residência em IA Generativa & RAG.
