import os
from dotenv import load_dotenv
from openai import OpenAI

# Carrega as variáveis de ambiente
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

# Utilizando o modelo pre definido
modelo = os.getenv("OPENAI_MODEL", "openai/gpt-4.1-mini")

response = client.chat.completions.create(
    model=modelo,
    max_tokens=500,
    messages=[
        {
        "role": "user", 
         "content": "Qual a capital do Brasil?"
        }
    ],
)

print(response.choices[0].message.content)