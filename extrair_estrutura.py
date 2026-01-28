# -*- coding: utf-8 -*-
"""Extrai estrutura completa do PDF original para análise."""
import fitz
import json

pdf_orig = r"c:\Users\leona\OneDrive\Área de Trabalho\MAST CELL ACTIVATION QUESTIONNAIRE.pdf"
doc = fitz.open(pdf_orig)

estrutura = []

for num_pag, pag in enumerate(doc[:2]):  # Primeiras 2 páginas
    print(f"\n=== PÁGINA {num_pag + 1} ===")
    
    # Extrair texto com coordenadas
    blocos = pag.get_text("dict", flags=fitz.TEXT_PRESERVE_WHITESPACE)
    
    for bloco in blocos.get("blocks", []):
        if bloco.get("type") == 0:  # Texto
            for linha in bloco.get("lines", []):
                for span in linha.get("spans", []):
                    texto = span.get("text", "").strip()
                    if texto:
                        bbox = span.get("bbox")
                        fonte = span.get("font", "")
                        tamanho = span.get("size", 0)
                        
                        print(f"[{bbox[0]:.1f}, {bbox[1]:.1f}] {fonte} {tamanho:.1f}pt: '{texto[:50]}'")
                        
                        estrutura.append({
                            "pagina": num_pag + 1,
                            "texto": texto,
                            "x": bbox[0],
                            "y": bbox[1],
                            "largura": bbox[2] - bbox[0],
                            "altura": bbox[3] - bbox[1],
                            "fonte": fonte,
                            "tamanho": tamanho
                        })
    
    # Extrair formas (checkboxes, linhas)
    print(f"\n--- Formas na página {num_pag + 1} ---")
    desenhos = pag.get_drawings()
    print(f"Total de {len(desenhos)} elementos de desenho")

doc.close()

# Salvar estrutura em JSON
with open("output/estrutura_original.json", "w", encoding="utf-8") as f:
    json.dump(estrutura, f, indent=2, ensure_ascii=False)

print(f"\n\n[OK] Estrutura salva em output/estrutura_original.json ({len(estrutura)} elementos)")
