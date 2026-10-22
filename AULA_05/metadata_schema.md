## Schema final

|      Campo      |                  DescriçãO                      |

| `fonte`         | Nome do arquivo .md de origem                   |
| `documento_id`  | Identificador do documento                      |
| `chunk_index`   | Posição do chunk dentro do documento            |
| `estrategia`    | Estratégia de chunking utilizada na Aula 04     |
| `chunk_size`    | Configuração de tamanho utilizada               |
| `chunk_overlap` | Configuração de overlap utilizada               |
| `n_caracteres`  | Tamanho real do chunk                           |
| `tema`          | Tema principal relacionado ao conteúdo do chunk |
| `tipo_conteudo` | Classificação do conteúdo do chunk              |
| `origem_chunk`  | Grupo de resultados de onde o chunk foi obtido  |

## Justificativa dos campos adicionados

# TEMA -> Permite identificar e organizar os chunks de acordo com o assunto principal abordado

 Quais chunks estão relacionados a determinado tema?

# TIPO_CONTEUDO -> Permite classificar o tipo de informação presente no chunk

O chunk contém teoria, exemplo ou resultado experimental?

# ORIGEM_CHUNCK -> Permite manter a rastreabilidade do chunk em relação aos resultados gerados

De qual grupo de resultados da Aula 04 esse chunk foi obtido?

## Exemplo preenchido de um chunk real

 json
 {
     "fonte": "attention_is_all_you_need.md",
     "documento_id": "attention_is_all_you_need",
     "chunk_index": 1,
     "estrategia": "Fixo",
     "chunk_size": 500,
     "chunk_overlap": 50,
     "n_caracteres": 520,
     "tema": "Transformers e atenção",
     "tipo_conteudo": "teoria",
     "origem_chunk": "grupo_05"
 }

## RESPOSTAS

# 1. Qual campo você incluiria se precisasse citar a fonte na resposta final do RAG, informando ao usuário exatamente de onde veio a informação?

O campo fonte, pois identifica o arquivo de origem da informação recuperada.

# 2. Por que chunk_index é útil?

O chunk_index permite identificar a posição do chunk dentro do documento. Caso o trecho recuperado esteja cortado no meio de uma explicação, ele permite localizar os chunks próximos e recuperar o contexto que ficou de fora.