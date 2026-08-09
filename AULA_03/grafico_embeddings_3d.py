import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sentence_transformers import SentenceTransformer


# Modelo de embeddings
modelo = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

# Termos da atividade
termos = [
    "gato",
    "felino",
    "cachorro",
    "carro",
    "caminhão",
    "moto",
    "banana",
    "maça",
    "goiaba"
]

# Convertendo os termos em embeddings
vetores = modelo.encode(termos)

# Normalizando 
normas = np.linalg.norm(vetores, axis=1, keepdims=True)
vetores_normalizados = vetores / normas


# Reduzindo a 3 dimensões
pca = PCA(n_components=3)
vetores_3d = pca.fit_transform(vetores_normalizados)


grupos = {
    "Animais": ["gato", "felino", "cachorro"],
    "Veículos": ["carro", "caminhão", "moto"],
    "Frutas": ["banana", "maça", "goiaba"]
}


cores = {
    "Animais": "blue",
    "Veículos": "red",
    "Frutas": "green"
}


# Criação do gráfico 3D
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection="3d")


# Adicionando os termos ao gráfico
for termo, coordenada in zip(termos, vetores_3d):

    x = coordenada[0]
    y = coordenada[1]
    z = coordenada[2]

    # Descobre a qual grupo o termo pertence
    for grupo, palavras in grupos.items():
        if termo in palavras:
            cor = cores[grupo]
            break

    ax.scatter(
        x,
        y,
        z,
        color=cor,
        s=100
    )

    ax.text(
        x,
        y,
        z,
        termo,
        fontsize=10
    )


# Criando a legenda
for grupo, cor in cores.items():
    ax.scatter([], [], [], color=cor, s=100, label=grupo)

ax.legend()

ax.set_title("Visualização 3D dos Embeddings")

ax.set_xlabel("Componente 1")
ax.set_ylabel("Componente 2")
ax.set_zlabel("Componente 3")

plt.show()