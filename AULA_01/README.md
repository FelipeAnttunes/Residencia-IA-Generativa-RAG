# Aula 01 — Primeira Integração com LLM via API

## Sobre a aula

Nesta aula foi realizada a primeira integração com um **Large Language Model (LLM)** através de uma API.

O objetivo foi compreender os conceitos básicos necessários para realizar uma chamada a um modelo de linguagem utilizando Python, desde a configuração das variáveis de ambiente até o envio de uma pergunta e recebimento da resposta gerada pelo modelo.

---

## Objetivos

* Realizar a primeira chamada para um LLM através de API.
* Configurar variáveis de ambiente com segurança.
* Utilizar o SDK da OpenAI para realizar requisições.
* Configurar um modelo de linguagem através do `.env`.
* Compreender a estrutura básica de uma requisição para um LLM.
* Controlar a quantidade máxima de tokens da resposta.

---

## Estrutura

```text
AULA_01/
│
├── hello_llm.py
├── hello_llm.ipynb
├── .env
└── README.md
```

> O arquivo `.env` contém informações sensíveis e não deve ser versionado no Git.

---

# 1. Implementação em Python

O arquivo `hello_llm.py` apresenta uma implementação simples para realizar uma chamada ao modelo.

O fluxo é:

```text
Variáveis de ambiente
        ↓
Configuração do cliente
        ↓
Seleção do modelo
        ↓
Envio da mensagem
        ↓
Resposta do LLM
```

A aplicação utiliza:

* `python-dotenv` para carregar as variáveis de ambiente;
* `OpenAI SDK` para realizar a comunicação com a API;
* `OpenRouter` como provedor de acesso ao modelo;
* `openai/gpt-4.1-mini` como modelo configurado.

---

# 2. Notebook

O arquivo `hello_llm.ipynb` apresenta o mesmo conceito de integração com LLM em formato de notebook.

O notebook documenta passo a passo:

1. Importação das bibliotecas.
2. Carregamento das variáveis de ambiente.
3. Inicialização do cliente.
4. Configuração do modelo.
5. Envio de uma mensagem para o LLM.
6. Exibição da resposta gerada.

A utilização do notebook permite executar e visualizar cada etapa individualmente.

---

# 3. Configuração

As informações de acesso à API são armazenadas em variáveis de ambiente.

Exemplo:

```env
OPENAI_API_KEY=sua_chave
OPENAI_BASE_URL=https://openrouter.ai/api/v1
OPENAI_MODEL=openai/gpt-4.1-mini
```

A chave da API não deve ser exposta ou adicionada ao repositório.

O arquivo `.env` deve permanecer protegido pelo `.gitignore`.

---

# 4. Parâmetro `max_tokens`

Nas requisições foi utilizado:

```python
max_tokens=500
```

Esse parâmetro estabelece um limite para a quantidade máxima de tokens que podem ser gerados na resposta do modelo.

Além de controlar o tamanho da resposta, definir um limite adequado ajuda a evitar solicitações desnecessariamente grandes e contribui para o controle do consumo da API.

---

# 5. Execução

Com o ambiente virtual ativado e as dependências instaladas, o script pode ser executado com:

```bash
python hello_llm.py
```

O programa realiza uma pergunta ao modelo e imprime a resposta recebida.

O notebook pode ser executado diretamente pelo VS Code ou por outro ambiente compatível com Jupyter.

---

# Tecnologias utilizadas

* Python
* OpenAI SDK
* OpenRouter API
* python-dotenv
* Jupyter Notebook
* VS Code

---

# Conclusão

A Aula 01 apresenta o primeiro contato prático com **LLMs através de APIs**, estabelecendo a base para os conteúdos posteriores da residência.

A partir dessa integração inicial, as aulas seguintes avançam para preparação de documentos, embeddings, busca semântica e conceitos relacionados a arquiteturas RAG.
