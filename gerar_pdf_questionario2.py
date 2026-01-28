# -*- coding: utf-8 -*-
"""PDF Questionário 2: Síndrome Liberação Mediadores Mastócitos PT-BR. Layout simples."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas as pdf_canvas

from textos_questionario2_pt import *

def quebrar(txt, max_c=95):
    linhas = []
    s = txt.replace("\n", " ").strip()
    while s:
        if len(s) <= max_c:
            linhas.append(s)
            break
        pos = s.rfind(" ", 0, max_c + 1)
        linhas.append(s[:(pos if pos > 0 else max_c)])
        s = s[(pos if pos > 0 else max_c):].strip()
    return linhas


def gerar_pdf(saida):
    c = pdf_canvas.Canvas(saida, pagesize=letter)
    w, h = letter
    x = 50
    y = h - 50
    
    def item(txt, val=None):
        nonlocal y
        c.setFont("Helvetica", 8)
        c.drawString(x, y, txt[:80])
        c.rect(420, y - 3, 4, 4)
        if val is not None:
            c.drawString(435, y, str(val))
        c.line(450, y, 480, y)
        y -= 12
    
    # PÁGINA 1
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x, y, "Questionario Sindrome de Liberacao de Mediadores dos Mastocitos")
    y -= 16
    c.setFont("Helvetica", 9)
    c.drawString(x, y, "Nome do paciente ________________________   Data ______________")
    y -= 11
    c.drawString(x, y, "Idade ____   Data de nascimento _______________")
    y -= 16
    for lin in quebrar(INSTRUCOES_1):
        c.setFont("Helvetica", 8)
        c.drawString(x, y, lin)
        y -= 11
    y -= 4
    for lin in quebrar(INSTRUCOES_2 + " " + INSTRUCOES_3):
        c.drawString(x, y, lin)
        y -= 11
    y -= 4
    c.drawString(x, y, ESCALA_1_10)
    y -= 14
    
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, "CONSTITUCIONAL")
    c.drawString(360, y, "Aplica-se")
    c.drawString(430, y, "Intensidade")
    y -= 12
    item(ITEM_DEBILIDADE, 1)
    item(ITEM_FADIGA_CRISES, 1)
    item(ITEM_PESO, 1)
    y -= 4
    c.drawString(x, y, "Queixas de qualquer tipo, incluindo as abaixo, sao agravadas por:")
    y -= 12
    item(ITEM_PRIVACAO_SONO, 1)
    item(ITEM_FOME, 1)
    item(ITEM_ALIMENTOS_HISTAMINA[:80], 1)
    item(ITEM_ALCOOL, 0)
    item(ITEM_ESFORCO, 0)
    item(ITEM_CALOR, 0)
    item(ITEM_FRIO, 0)
    item(ITEM_STRESS, 0)
    y -= 6
    
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, "OLHOS/OUVIDOS/NARIZ/BOCA")
    y -= 10
    c.drawString(x, y, "Os seguintes ocorrem repetidamente ou podem ser constantes:")
    y -= 12
    item(ITEM_OUVIDOS)
    item(ITEM_OLHOS)
    item(ITEM_NARIZ)
    item(ITEM_BOCA)
    y -= 4
    c.setFont("Helvetica", 8)
    c.drawString(x, y, SCORE_1)
    c.rect(420, y - 3, 4, 4)
    c.drawString(435, y, "1")
    y -= 12
    
    c.setFont("Helvetica", 8)
    c.drawCentredString(w / 2, 30, "-- 1 de 8 --")
    
    # PÁGINA 2
    c.showPage()
    y = h - 50
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, "TORAX E CORACAO")
    y -= 10
    c.drawString(x, y, SINTOMAS_REPETIDOS)
    y -= 12
    item(ITEM_DOR_TORAX[:80], 1)
    item(ITEM_PALPITACOES, 1)
    item(ITEM_FLUSHING[:80], 2)
    item(ITEM_AFRONTAMENTOS[:80], 2)
    item(ITEM_TONTURA[:80])
    item(ITEM_PA[:80])
    y -= 4
    c.setFont("Helvetica", 8)
    c.drawString(x, y, SCORE_2)
    c.rect(420, y - 3, 4, 4)
    c.drawString(435, y, "2")
    y -= 12
    item(ITEM_RELOGIO[:80])
    y -= 6
    
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, "PULMOES")
    y -= 10
    c.drawString(x, y, SINTOMAS_REPETIDOS)
    y -= 12
    item(ITEM_TOSSE)
    item(ITEM_FALTA_AR)
    item(ITEM_ASMA)
    y -= 4
    c.setFont("Helvetica", 8)
    c.drawString(x, y, SCORE_1_PULMOES)
    c.rect(420, y - 3, 4, 4)
    c.drawString(435, y, "1")
    y -= 14
    
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, "ABDOMEN")
    y -= 10
    c.drawString(x, y, SINTOMAS_REPETIDOS)
    y -= 12
    item(ITEM_NAUSEAS, 1)
    item(ITEM_DOR_ABDOMEN, 1)
    item(ITEM_DOR_ARDOR, 1)
    item(ITEM_DOR_CRAMPAS, 1)
    item(ITEM_DIARREIA, 1)
    item(ITEM_INCHACO, 1)
    item(ITEM_ADESOES[:80])
    
    c.setFont("Helvetica", 8)
    c.drawCentredString(w / 2, 30, "-- 2 de 8 --")
    
    # PÁGINA 3
    c.showPage()
    y = h - 50
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, "URINA/PELVE")
    y -= 10
    c.drawString(x, y, SINTOMAS_REPETIDOS)
    y -= 12
    item(ITEM_BEXIGA[:80], 1)
    c.setFont("Helvetica", 8)
    c.drawString(x, y, ITEM_BEXIGA_NOTA)
    y -= 10
    item(ITEM_SEM_MEDICO[:80])
    y -= 8
    
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, "NEUROLOGICO")
    y -= 10
    c.drawString(x, y, SINTOMAS_REPETIDOS)
    y -= 12
    item(ITEM_CEFALEIAS[:80], 1)
    item(ITEM_NEVOA[:80], 1)
    item(ITEM_NEUROPATIA[:80], 1)
    y -= 6
    
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, "PELE - ver ultima pagina para exemplos fotograficos")
    y -= 10
    c.drawString(x, y, SINTOMAS_REPETIDOS)
    y -= 12
    item(ITEM_URTICARIA, 1)
    item(ITEM_COMICHAO, 0)
    item(ITEM_ACNE[:80], 1)
    item(ITEM_COMICHAO_ANAL, 1)
    item(ITEM_INCHACO_PELE, 1)
    item(ITEM_MANCHAS, 2)
    item(ITEM_HEMANGIOMAS, 1)
    y -= 6
    
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, "HEMATOLOGICO")
    y -= 10
    c.drawString(x, y, SINTOMAS_REPETIDOS)
    y -= 12
    c.setFont("Helvetica", 8)
    c.drawString(x, y, ITEM_NEVOES)
    c.rect(420, y - 3, 4, 4)
    c.line(450, y, 480, y)
    y -= 10
    c.drawString(x + 5, y, "e/ou")
    y -= 10
    c.drawString(x, y, ITEM_HEMORRAGIAS_NARIZ)
    c.rect(420, y - 3, 4, 4)
    c.line(450, y, 480, y)
    y -= 10
    c.drawString(x + 5, y, "e/ou")
    y -= 10
    c.drawString(x, y, ITEM_MENSTRUACAO[:80])
    c.rect(420, y - 3, 4, 4)
    c.line(450, y, 480, y)
    y -= 12
    c.drawString(x, y, SCORE_1_HEMA)
    c.rect(420, y - 3, 4, 4)
    c.drawString(435, y, "1")
    
    c.drawCentredString(w / 2, 30, "-- 3 de 8 --")
    
    # PÁGINAS 4-8: perguntas gerais, fotos, lab, procedures, diagnóstico
    c.showPage()
    y = h - 50
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, "OSSO")
    y -= 12
    item(ITEM_DOR_OSSO, 1)
    item(ITEM_OSTEOPOROSE[:80])
    c.setFont("Helvetica", 8)
    c.drawString(x + 5, y, "e/ou")
    y -= 10
    item(ITEM_CINTILOGRAFIA.replace("\n", " ")[:80])
    y -= 4
    c.drawString(x, y, SCORE_1_OSSEO)
    c.rect(420, y - 3, 4, 4)
    c.drawString(435, y, "1")
    y -= 14
    
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, PERGUNTAS_GERAIS)
    y -= 12
    c.setFont("Helvetica", 8)
    item(PERGUNTA_FRIOS[:80], 1)
    item(PERGUNTA_EPISODICO, 1)
    item(PERGUNTA_PERIODOS, 1)
    item(PERGUNTA_ANTIHISTAMINICOS[:80], 1)
    item(PERGUNTA_INICIO[:80])
    y -= 4
    c.drawString(x, y, SE_SIM_EVENTOS)
    y -= 8
    c.line(x, y, x + 400, y)
    y -= 12
    y_inicial = y
    for lin in quebrar(PERGUNTA_FAMILIA, 80):
        c.drawString(x, y, lin)
        y -= 11
    c.rect(420, y_inicial - 3, 4, 4)
    y -= 4
    c.drawString(x, y, LISTA_FAMILIARES)
    y -= 12
    c.drawString(x, y, LISTA_MEDICAMENTOS)
    y -= 8
    for _ in range(4):
        c.line(x, y, x + 400, y)
        y -= 10
    y -= 4
    c.drawString(x, y, ALERGIAS_MEDICAMENTOS)
    y -= 8
    c.line(x, y, x + 400, y)
    y -= 8
    c.line(x, y, x + 400, y)
    y -= 10
    c.drawString(x, y, ALERGIAS_ALIMENTOS)
    y -= 8
    c.line(x, y, x + 400, y)
    
    c.drawCentredString(w / 2, 30, "-- 4 de 8 --")
    
    # PÁGINA 5
    c.showPage()
    y = h - 50
    c.setFont("Helvetica", 8)
    c.drawString(x, y, REACOES_AMBIENTAIS)
    y -= 8
    c.line(x, y, x + 400, y)
    y -= 10
    c.drawString(x, y, EXPOSICAO_BOLOR)
    y -= 8
    c.line(x, y, x + 400, y)
    y -= 10
    c.drawString(x, y, HISTORIAL_CARRAÇA)
    y -= 8
    c.line(x, y, x + 400, y)
    y -= 10
    c.drawString(x, y, PESO_ALTURA)
    y -= 18
    
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x, y, FOTOS_PELE_TITULO)
    y -= 14
    c.setFont("Helvetica", 8)
    for lin in FOTOS_ITENS.split("\n"):
        c.drawString(x, y, lin)
        y -= 12
    
    c.drawCentredString(w / 2, 30, "-- 5 de 8 --")
    
    # PÁGINA 6 (Lab)
    c.showPage()
    y = h - 50
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, DADOS_LABORATORIAIS)
    y -= 10
    c.drawString(x, y, LAB_INTRO)
    y -= 12
    c.setFont("Helvetica", 7)
    for lin in quebrar(LAB_HIPERBILI, 85):
        c.drawString(x, y, lin)
        y -= 9
    c.rect(420, y + 6, 4, 4)
    y -= 4
    c.drawString(x, y, "Aumento das transaminases:")
    y -= 9
    for lin in ["  γGT e/ou", "  ALT e/ou", "  AST e/ou"]:
        c.drawString(x, y, lin)
        c.rect(420, y - 2, 4, 4)
        y -= 9
    y -= 4
    c.drawString(x, y, LAB_SCORE_1)
    c.rect(420, y - 2, 4, 4)
    c.drawString(435, y, "1")
    y -= 9
    c.drawString(x, y, LAB_AST_10[:85])
    c.rect(420, y - 2, 4, 4)
    c.drawString(435, y, "-1")
    y -= 9
    c.drawString(x, y, LAB_HIPERCOL[:85])
    c.rect(420, y - 2, 4, 4)
    c.drawString(435, y, "1")
    y -= 9
    c.drawString(x, y, LAB_AUTOANTICORPOS[:85])
    c.rect(420, y - 2, 4, 4)
    c.drawString(435, y, "1")
    y -= 14
    
    c.setFont("Helvetica-Bold", 7)
    c.drawString(x, y, LAB_MASTOCITOS)
    y -= 9
    c.setFont("Helvetica", 7)
    lab_lista = [
        (LAB_TRIPTASE_NORMAL, "0"), (LAB_TRIPTASE_MARGINAL, "3"), (LAB_TRIPTASE_2X, "10"),
        (LAB_HISTAMINA_NORMAL, "0"), (LAB_HISTAMINA_MARGINAL, "3"), (LAB_HISTAMINA_2X, "10"),
        (LAB_PGD2_NORMAL, "0"), (LAB_PGD2_MARGINAL, "3"), (LAB_PGD2_2X, "10"),
        (LAB_HEPARINA_NORMAL, "0"), (LAB_HEPARINA_ELEV, "3"),
        (LAB_CROMOGRANINA_NORMAL, "0"), (LAB_CROMOGRANINA_ELEV, "3"),
        (LAB_LTE4_NORMAL, "0"), (LAB_LTE4_MARGINAL, "1"), (LAB_LTE4_10X, "5"), (LAB_LTE4_10X_MAIS, "10"),
        (LAB_NMH_NORMAL, "0"), (LAB_NMH_MARGINAL, "1"), (LAB_NMH_10X, "5"), (LAB_NMH_10X_MAIS, "10"),
        (LAB_2_3_DINOR_NORMAL, "0"), (LAB_2_3_DINOR_MARGINAL, "1"),
        (LAB_2_3_DINOR_10X, "5"), (LAB_2_3_DINOR_10X_MAIS, "10"),
    ]
    for txt, val in lab_lista:
        c.drawString(x, y, txt[:75])
        c.rect(420, y - 2, 4, 4)
        c.drawString(435, y, val)
        y -= 8
    y -= 4
    c.drawString(x, y, LAB_OUTROS[:75])
    c.rect(420, y - 2, 4, 4)
    c.drawString(435, y, "0")
    y -= 8
    c.line(x, y, x + 400, y)
    
    c.drawCentredString(w / 2, 30, "-- 6 de 8 --")
    
    # PÁGINA 7 (Procedures)
    c.showPage()
    y = h - 50
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x, y, PROCEDIMENTOS_IMAGEM)
    y -= 12
    c.drawString(x, y, PROC_EGD)
    y -= 10
    c.setFont("Helvetica", 7)
    for txt, val in [(PROC_EGD_0, "0"), ("ou " + PROC_EGD_1.replace("\n", " "), "1"),
                     ("ou " + PROC_EGD_3.replace("\n", " "), "3"), ("ou " + PROC_EGD_5.replace("\n", " "), "5"),
                     ("ou " + PROC_EGD_10.replace("\n", " "), "10")]:
        c.drawString(x, y, txt[:85])
        c.rect(420, y - 2, 4, 4)
        c.drawString(435, y, val)
        y -= 10
    y -= 6
    c.setFont("Helvetica-Bold", 7)
    c.drawString(x, y, PROC_COLON)
    y -= 10
    c.setFont("Helvetica", 7)
    for txt, val in [(PROC_COLON_0, "0"), ("ou " + PROC_COLON_1.replace("\n", " "), "1"),
                     ("ou " + PROC_COLON_5.replace("\n", " "), "5"), ("ou " + PROC_COLON_10.replace("\n", " "), "10")]:
        c.drawString(x, y, txt[:85])
        c.rect(420, y - 2, 4, 4)
        c.drawString(435, y, val)
        y -= 10
    
    c.drawCentredString(w / 2, 30, "-- 7 de 8 --")
    
    # PÁGINA 8 (Diagnóstico)
    c.showPage()
    y = h - 50
    c.setFont("Helvetica", 7)
    for lin in quebrar(DIAG_DIF_TITULO, 95):
        c.drawString(x, y, lin)
        y -= 9
    y -= 6
    c.drawString(x, y, SOMA_9_13)
    y -= 9
    c.drawString(x, y, SOMA_14)
    y -= 10
    c.drawString(x, y, "Soma de pontos: ______   Diagnostico: sindrome de liberacao de mediadores dos mastocitos")
    c.rect(420, y - 2, 4, 4)
    y -= 14
    
    c.setFont("Helvetica-Bold", 7)
    for lin in quebrar(DIAG_DIF_LISTA_TITULO, 95):
        c.drawString(x, y, lin)
        y -= 9
    y -= 6
    c.setFont("Helvetica", 7)
    for txt in [ENDOCRINAS, DIABETES, PORFIRIA, HIPERBILI_HERED, TIROIDE, FABRY,
                GASTROINTESTINAIS, HELICOBACTER, ENTERITE, PARASITOSES, DOENCA_INFLAMATORIA, DOENCA_CELIACA,
                INTOLERANCIA_AÇUCAR, COLITE_MICROSCOPICA, AMILOIDOSE, ADESOES_VOLVULO, HEPATITE, COLECISTITE,
                LIGAMENTO_ARCO, IMUNOLOGICAS_NEOPLASICAS, CARCINOIDE, FEOCOCROMOCITOMA, TUMORES_PANCREAS,
                ALERGIA_ALIMENTAR, SINDROME_HIPEREOSINOFILICA, ANGIOEDEMA_HERED, VASCULITE, LINFOMAS_INTESTINAIS]:
        c.drawString(x, y, txt[:90])
        y -= 8
    
    c.drawCentredString(w / 2, 30, "-- 8 de 8 --")
    
    c.save()
    return saida


if __name__ == "__main__":
    out = "output/Questionario_Sindrome_Liberacao_Mediadores_Mastocitos_PT.pdf"
    os.makedirs("output", exist_ok=True)
    gerar_pdf(out)
    print(f"PDF gerado: {out}")
