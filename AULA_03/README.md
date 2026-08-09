# Aula 03 - Embeddings e Similaridade Semântica

Nesta aula foram explorados conceitos relacionados a embeddings, comparação de vetores e representação visual de embeddings.

O objetivo foi entender como textos e palavras podem ser transformados em vetores numéricos e como esses vetores podem ser comparados para identificar relações de proximidade e similaridade.

## Conteúdos trabalhados

- Geração de embeddings
- Representação de textos como vetores
- Distância Euclidiana
- Similaridade de Cosseno
- Distância de Cosseno
- Comparação entre embeddings
- Redução de dimensionalidade com PCA
- Visualização de embeddings em gráfico 3D

## Arquivos

### `embeddings.py`

Responsável pela geração de embeddings utilizando a API da OpenRouter e o modelo definido no arquivo `.env`.

O código recebe textos e transforma cada um deles em um vetor numérico, permitindo representar seu conteúdo de forma que possa ser utilizado em cálculos de similaridade.

Também são exibidas informações sobre o modelo utilizado, quantidade de dimensões do embedding e alguns valores do vetor gerado.

### `embeddings_distancia.py`

Utiliza embeddings gerados a partir de palavras e realiza comparações entre diferentes termos.

Foram utilizadas as palavras:

- gato
- felino
- cachorro
- carro
- caminhão
- moto
- banana
- maça
- goiaba

O arquivo implementa:

- Distância Euclidiana
- Similaridade de Cosseno
- Distância de Cosseno

As métricas são utilizadas para analisar a proximidade entre os vetores gerados pelos embeddings.

### `grafico_embeddings_3d.py`

Responsável pela representação visual dos embeddings.

Os vetores possuem muitas dimensões e, por isso, é utilizado o PCA (Principal Component Analysis) para reduzir os embeddings para três dimensões.

Os pontos são então apresentados em um gráfico 3D, permitindo visualizar a distribuição dos termos no espaço vetorial.

Os termos também são agrupados por categorias:

- Animais
- Veículos
- Frutas

Cada grupo recebe uma cor diferente para facilitar a análise visual.

## Tecnologias utilizadas

- Python
- NumPy
- Pandas
- Sentence Transformers
- OpenAI SDK
- OpenRouter
- Scikit-learn
- Matplotlib
- PCA

## Conceito principal

Embeddings representam palavras e textos como vetores numéricos. A partir desses vetores é possível calcular a proximidade entre diferentes conteúdos.

A distância Euclidiana mede a distância entre os vetores, enquanto a Similaridade de Cosseno permite analisar o quanto eles possuem uma orientação semelhante.

O PCA é utilizado para reduzir a quantidade de dimensões dos embeddings e possibilitar sua visualização em um gráfico 3D.

## Objetivo da aula

Compreender como embeddings podem ser utilizados para representar informações, comparar conteúdos semanticamente relacionados e visualizar suas relações em um espaço vetorial.