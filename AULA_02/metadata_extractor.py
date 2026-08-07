from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

markdown_folder = Path("markdown")
json_folder = Path("json")

json_folder.mkdir(exist_ok=True)


def extract_metadata(markdown_file):

    document_text = markdown_file.read_text(encoding="utf-8")

    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL"),
        messages=[
            {
                "role": "system",
                "content": (
                    "Você é um especialista em análise de artigos científicos. "
                    "Extraia o título, os autores, o ano de publicação, o resumo e as palavras-chave. "
                    "Se alguma informação não estiver presente, retorne null."
                )
            },
            {
                "role": "user",
                "content": document_text
            }
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "metadata",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "titulo": {
                            "type": ["string", "null"]
                        },
                        "autores": {
                            "type": ["array", "null"],
                            "items": {
                                "type": "string"
                            }
                        },
                        "ano": {
                            "type": ["integer", "null"]
                        },
                        "resumo": {
                            "type": ["string", "null"]
                        },
                        "palavras_chave": {
                            "type": ["array", "null"],
                            "items": {
                                "type": "string"
                            }
                        }
                    },
                    "required": [
                        "titulo",
                        "autores",
                        "ano",
                        "resumo",
                        "palavras_chave"
                    ],
                    "additionalProperties": False
                }
            }
        },
        temperature=0,
        max_tokens=500

)
    metadata = json.loads(response.choices[0].message.content)

    output_file = json_folder / markdown_file.with_suffix(".json").name

    output_file.write_text(
        json.dumps(metadata, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print(f"Gerado: {output_file.name}")


for markdown_file in markdown_folder.glob("*.md"):
    print(f"Processando: {markdown_file.name}")
    extract_metadata(markdown_file)

print("Processo concluído!")