# -*- coding: utf-8 -*-
"""Script principal: gera os dois questionários em PDF PT-BR (layout limpo e legível)."""
import os
from gerar_pdf_questionario1 import gerar_pdf as gerar_q1
from gerar_pdf_questionario2 import gerar_pdf as gerar_q2

os.makedirs("output", exist_ok=True)

print("Gerando Questionario 1...")
gerar_q1("output/Questionario_Ativacao_Mastocitos_PT.pdf")
print("[OK] Questionario 1 gerado.")

print("Gerando Questionario 2...")
gerar_q2("output/Questionario_Sindrome_Liberacao_Mediadores_Mastocitos_PT.pdf")
print("[OK] Questionario 2 gerado.")

print("\n[CONCLUIDO] Ambos os PDFs em: output/")
