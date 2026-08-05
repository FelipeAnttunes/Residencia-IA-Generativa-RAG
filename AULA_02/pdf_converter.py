import os

os.environ["TORCH_COMPILE_DISABLE"] = "1"

from docling.document_converter import DocumentConverter
from pathlib import Path


def converter_pdf_para_markdown(caminho_pdf, caminho_saida):

    converter = DocumentConverter()

    doc = converter.convert(caminho_pdf).document

    markdown = doc.export_to_markdown()

    arquivo_saida = Path(caminho_saida)

    arquivo_saida.write_text(
        markdown,
        encoding="utf-8"
    )

    print(f"Convertido: {arquivo_saida.name}")


converter_pdf_para_markdown(
    "pdfs/twitter_algoritmo.pdf",
    "markdown/twitter_algoritmo.md"
)