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


pasta_pdfs = Path("pdfs")
pasta_markdown = Path("markdown")

pasta_markdown.mkdir(exist_ok=True)

for arquivo_pdf in pasta_pdfs.glob("*.pdf"):

    arquivo_saida = pasta_markdown / f"{arquivo_pdf.stem}.md"

    if arquivo_saida.exists():
        print(f"Já existe: {arquivo_saida.name}")
        continue

    converter_pdf_para_markdown(
        arquivo_pdf,
        arquivo_saida
    )