# -*- coding: utf-8 -*-
"""Extrai TODAS as strings únicas do PDF original para criar dicionário completo."""
import fitz

pdf_orig = r"c:\Users\leona\OneDrive\Área de Trabalho\MAST CELL ACTIVATION QUESTIONNAIRE.pdf"
doc = fitz.open(pdf_orig)

strings_unicas = set()

for pag in doc:
    blocos = pag.get_text("dict", flags=fitz.TEXT_PRESERVE_WHITESPACE)
    for bloco in blocos.get("blocks", []):
        if bloco.get("type") == 0:
            for linha in bloco.get("lines", []):
                for span in linha.get("spans", []):
                    texto = span.get("text", "").strip()
                    if texto and len(texto) > 1:  # Ignorar caracteres isolados
                        strings_unicas.add(texto)

doc.close()

# Ordenar e salvar
strings_ordenadas = sorted(strings_unicas)

with open("output/strings_originais.txt", "w", encoding="utf-8") as f:
    for s in strings_ordenadas:
        # Escapar para facilitar copy-paste em Python
        s_escaped = s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
        f.write(f'"{s_escaped}": "",\n')

print(f"[OK] {len(strings_ordenadas)} strings extraídas -> output/strings_originais.txt")
print("\nPrimeiras 20 strings:")
for s in strings_ordenadas[:20]:
    print(f"  - {s[:70]}")
