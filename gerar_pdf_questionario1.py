# -*- coding: utf-8 -*-
"""PDF Questionário 1: Ativação Mastócitos PT-BR. Layout simples e limpo."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas as pdf_canvas

from textos_questionario1_pt import *

def quebrar_texto(texto, max_chars=95):
    """Quebra texto em linhas de até max_chars caracteres."""
    linhas = []
    s = texto.replace("\n", " ").strip()
    while s:
        if len(s) <= max_chars:
            linhas.append(s)
            break
        pos = s.rfind(" ", 0, max_chars + 1)
        if pos <= 0:
            pos = max_chars
        linhas.append(s[:pos])
        s = s[pos:].strip()
    return linhas


def gerar_pdf(saida):
    c = pdf_canvas.Canvas(saida, pagesize=letter)
    w, h = letter
    x = 50
    y = h - 50
    
    # PÁGINA 1
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, "QUESTIONARIO DE ATIVACAO DE MASTOCITOS")
    y -= 18
    c.setFont("Helvetica", 10)
    c.drawString(x, y, "Nome: ____________________________  Data nascimento: _________  Data: _________")
    y -= 20
    
    for lin in quebrar_texto(INSTRUCOES_1):
        c.setFont("Helvetica", 9)
        c.drawString(x, y, lin)
        y -= 13
    y -= 5
    
    c.drawString(x, y, PERGUNTA_FRIOS[:75] + "...")
    c.drawString(450, y, "Sim___ Nao___")
    y -= 13
    c.drawString(x, y, PERGUNTA_EPISODICO[:75] + "...")
    c.drawString(450, y, "Sim___ Nao___")
    y -= 13
    c.drawString(x, y, PERGUNTA_PERIODOS[:75])
    c.drawString(450, y, "Sim___ Nao___")
    y -= 18
    
    for lin in quebrar_texto(INSTRUCOES_2):
        c.drawString(x, y, lin)
        y -= 13
    y -= 2
    for lin in quebrar_texto(INSTRUCOES_3):
        c.drawString(x, y, lin)
        y -= 13
    y -= 8
    
    c.drawString(x, y, "Os seguintes sintomas ocorrem repetidamente ou podem ser constantes:")
    y -= 16
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, "SAUDE GERAL")
    c.drawString(360, y, "Aplica-se")
    c.drawString(430, y, "Intensidade")
    y -= 14
    
    def item(texto):
        nonlocal y
        c.setFont("Helvetica", 9)
        c.drawString(x, y, texto[:80])
        c.rect(420, y - 3, 4, 4)
        c.line(440, y, 470, y)
        y -= 13
    
    item(ITEM_DEBILIDADE)
    item(ITEM_FADIGA_CRISES)
    item(ITEM_PESO)
    y -= 6
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, "OLHOS, OUVIDOS, NARIZ E BOCA")
    y -= 14
    item(ITEM_OUVIDOS)
    item(ITEM_OLHOS)
    item(ITEM_NARIZ)
    item(ITEM_BOCA)
    
    c.setFont("Helvetica", 8)
    c.drawCentredString(w / 2, 30, "-- 1 de 6 --")
    
    # PÁGINA 2
    c.showPage()
    y = h - 50
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, "TORAX E CORACAO")
    y -= 14
    item(ITEM_DOR_TORAX)
    c.setFont("Helvetica", 8)
    c.drawString(x, y, ITEM_DOR_TORAX_NOTA[:80])
    y -= 11
    c.setFont("Helvetica", 9)
    item(ITEM_PALPITACOES)
    item(ITEM_FLUSHING)
    item(ITEM_AFRONTAMENTOS[:80])
    c.setFont("Helvetica", 8)
    c.drawString(x, y, ITEM_AFRONTAMENTOS_NOTA)
    y -= 11
    c.setFont("Helvetica", 9)
    item(ITEM_TONTURA)
    y -= 6
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, "PULMOES")
    y -= 14
    item(ITEM_TOSSE)
    item(ITEM_FALTA_AR)
    item(ITEM_ASMA)
    y -= 6
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, "ABDOMEN")
    y -= 14
    item(ITEM_INCHACO)
    item(ITEM_DOR_ABDOMEN)
    item(ITEM_DOR_ARDOR)
    item(ITEM_DOR_CRAMPAS)
    item(ITEM_DIARREIA)
    item(ITEM_NAUSEAS)
    y -= 4
    c.setFont("Helvetica", 9)
    c.drawString(x, y, PERGUNTA_ANTIHISTAMINICOS[:70] + "...")
    c.drawString(450, y, "Sim___ Nao___")
    y -= 13
    c.setFont("Helvetica", 8)
    c.drawString(x, y, PERGUNTA_ANTIHISTAMINICOS_NOTA)
    y -= 16
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, "URINA/PELVE")
    y -= 12
    c.setFont("Helvetica", 9)
    for lin in quebrar_texto(ITEM_BEXIGA, 80):
        c.drawString(x, y, lin)
        y -= 12
    c.setFont("Helvetica", 8)
    c.drawString(x, y, ITEM_BEXIGA_NOTA[:80])
    y -= 12
    
    c.setFont("Helvetica", 8)
    c.drawCentredString(w / 2, 30, "-- 2 de 6 --")
    
    # PÁGINA 3
    c.showPage()
    y = h - 50
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, "NEUROLOGICO E MUSCULO-ESQUELETICO")
    y -= 14
    item(ITEM_ENXAQUECA[:80])
    item(ITEM_NEVOA[:80])
    item(ITEM_NEUROPATIA[:80])
    c.setFont("Helvetica", 8)
    c.drawString(x, y, ITEM_NEUROPATIA_NOTA)
    y -= 11
    c.setFont("Helvetica", 9)
    item(ITEM_MUSCULO_ARTICULAR)
    y -= 6
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, "PELE (ver exemplos fotograficos no final)")
    y -= 14
    item(ITEM_URTICARIA)
    item(ITEM_HEMANGIOMAS)
    item(ITEM_ACNE[:80])
    item(ITEM_NODULOS)
    item(ITEM_INCHACO_PELE)
    item(ITEM_COMICHAO_ANAL)
    item(ITEM_QUEDA_CABELO)
    y -= 6
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, "HEMATOLOGICO")
    y -= 14
    item(ITEM_NEVOES)
    item(ITEM_HEMORRAGIAS_NARIZ)
    item(ITEM_MENSTRUACAO)
    
    c.setFont("Helvetica", 8)
    c.drawCentredString(w / 2, 30, "-- 3 de 6 --")
    
    # PÁGINA 4
    c.showPage()
    y = h - 50
    c.setFont("Helvetica", 9)
    c.drawString(x, y, "Algum dos sintomas ou queixas listados acima e agravado por:")
    y -= 14
    item(ITEM_ALIMENTOS_HISTAMINA[:80])
    item(ITEM_PRIVACAO_SONO)
    item(ITEM_FOME)
    y -= 6
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, "OSSO")
    y -= 14
    c.setFont("Helvetica", 9)
    item(ITEM_DOR_OSSO)
    item(ITEM_OSTEOPOROSE[:80])
    item(ITEM_CINTILOGRAFIA.replace("\n", " ")[:80])
    y -= 16
    
    for lin in ESCALA_SAUDE.split("\n"):
        c.drawString(x, y, lin)
        y -= 13
    y -= 16
    
    c.drawString(x, y, PERGUNTA_PERNAS_INQUIETAS[:75] + "...")
    c.drawString(450, y, "Sim___ Nao___")
    y -= 13
    for lin in quebrar_texto(PERGUNTA_PERNAS_INQUIETAS_ITENS.replace("\n", " "), 90):
        c.setFont("Helvetica", 8)
        c.drawString(x, y, lin)
        y -= 11
    y -= 4
    for lin in quebrar_texto(PERGUNTA_PERNAS_INQUIETAS_NOTA, 90):
        c.drawString(x, y, lin)
        y -= 11
    
    c.drawCentredString(w / 2, 30, "-- 4 de 6 --")
    
    # PÁGINA 5
    c.showPage()
    y = h - 50
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x, y, "PAGINA DE EXEMPLOS FOTOGRAFICOS DA PELE")
    y -= 20
    c.setFont("Helvetica", 9)
    for lin in FOTOS_ITENS.split("\n"):
        c.drawString(x, y, lin)
        y -= 14
    c.setFont("Helvetica", 8)
    c.drawCentredString(w / 2, 30, "-- 5 de 6 --")
    
    # PÁGINA 6
    c.showPage()
    c.setFont("Helvetica", 8)
    c.drawCentredString(w / 2, 30, "-- 6 de 6 --")
    
    c.save()
    return saida


if __name__ == "__main__":
    out = "output/Questionario_Ativacao_Mastocitos_PT.pdf"
    os.makedirs("output", exist_ok=True)
    gerar_pdf(out)
    print(f"PDF gerado: {out}")
