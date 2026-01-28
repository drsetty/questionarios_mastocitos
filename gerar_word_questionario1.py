# -*- coding: utf-8 -*-
"""Gera Questionário 1 em Word (.docx) com layout perfeito e editável."""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from textos_questionario1_pt import *
import os

def criar_questionario1_word(caminho_saida):
    doc = Document()
    
    # Margens
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.5)
        section.bottom_margin = Inches(0.5)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)
    
    # TÍTULO
    titulo = doc.add_paragraph()
    run = titulo.add_run("QUESTIONÁRIO DE ATIVAÇÃO DE MASTÓCITOS")
    run.bold = True
    run.font.size = Pt(14)
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # CABEÇALHO
    doc.add_paragraph("Nome: ______________________________  Data nascimento: _________  Data: _________")
    doc.add_paragraph()
    
    # INSTRUÇÕES
    p = doc.add_paragraph()
    p.add_run(INSTRUCOES_1).font.size = Pt(10)
    doc.add_paragraph()
    
    # PERGUNTAS SIM/NÃO
    doc.add_paragraph(f"{PERGUNTA_FRIOS}  Sim___ Não___")
    doc.add_paragraph(f"{PERGUNTA_EPISODICO}  Sim___ Não___")
    doc.add_paragraph(f"{PERGUNTA_PERIODOS}  Sim___ Não___")
    doc.add_paragraph()
    
    # INSTRUÇÕES 2
    doc.add_paragraph(INSTRUCOES_2)
    doc.add_paragraph(INSTRUCOES_3)
    doc.add_paragraph()
    
    doc.add_paragraph("Os seguintes sintomas ocorrem repetidamente ou podem ser constantes:")
    doc.add_paragraph()
    
    # SEÇÃO: SAÚDE GERAL
    p = doc.add_paragraph()
    run = p.add_run("SAÚDE GERAL")
    run.bold = True
    run.font.size = Pt(11)
    
    # Tabela para questões
    table = doc.add_table(rows=4, cols=3)
    table.style = 'Light Grid Accent 1'
    
    # Cabeçalho da tabela
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Intensidade"
    
    # Questões
    questoes_gerais = [
        ITEM_DEBILIDADE,
        ITEM_FADIGA_CRISES,
        ITEM_PESO
    ]
    
    for i, questao in enumerate(questoes_gerais, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: OLHOS, OUVIDOS, NARIZ E BOCA
    p = doc.add_paragraph()
    run = p.add_run("OLHOS, OUVIDOS, NARIZ E BOCA")
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=5, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Intensidade"
    
    questoes_olhos = [
        ITEM_OUVIDOS,
        ITEM_OLHOS,
        ITEM_NARIZ,
        ITEM_BOCA
    ]
    
    for i, questao in enumerate(questoes_olhos, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: TÓRAX E CORAÇÃO
    p = doc.add_paragraph()
    run = p.add_run("TÓRAX E CORAÇÃO")
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=6, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Intensidade"
    
    questoes_torax = [
        ITEM_DOR_TORAX + "\n" + ITEM_DOR_TORAX_NOTA,
        ITEM_PALPITACOES,
        ITEM_FLUSHING,
        ITEM_AFRONTAMENTOS + "\n" + ITEM_AFRONTAMENTOS_NOTA,
        ITEM_TONTURA
    ]
    
    for i, questao in enumerate(questoes_torax, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: PULMÕES
    p = doc.add_paragraph()
    run = p.add_run("PULMÕES")
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=4, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Intensidade"
    
    questoes_pulmoes = [
        ITEM_TOSSE,
        ITEM_FALTA_AR,
        ITEM_ASMA
    ]
    
    for i, questao in enumerate(questoes_pulmoes, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: ABDÔMEN
    p = doc.add_paragraph()
    run = p.add_run("ABDÔMEN")
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=7, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Intensidade"
    
    questoes_abdomen = [
        ITEM_INCHACO,
        ITEM_DOR_ABDOMEN,
        ITEM_DOR_ARDOR,
        ITEM_DOR_CRAMPAS,
        ITEM_DIARREIA,
        ITEM_NAUSEAS
    ]
    
    for i, questao in enumerate(questoes_abdomen, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = "_____"
    
    doc.add_paragraph()
    doc.add_paragraph(f"{PERGUNTA_ANTIHISTAMINICOS}  Sim___ Não___")
    p = doc.add_paragraph()
    p.add_run(PERGUNTA_ANTIHISTAMINICOS_NOTA).font.size = Pt(9)
    doc.add_paragraph()
    
    # SEÇÃO: URINA/PELVE
    p = doc.add_paragraph()
    run = p.add_run("URINA/PELVE")
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=2, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Intensidade"
    
    row = table.rows[1]
    row.cells[0].text = ITEM_BEXIGA + "\n" + ITEM_BEXIGA_NOTA
    row.cells[1].text = "☐"
    row.cells[2].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: NEUROLÓGICO E MÚSCULO-ESQUELÉTICO
    p = doc.add_paragraph()
    run = p.add_run("NEUROLÓGICO E MÚSCULO-ESQUELÉTICO")
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=5, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Intensidade"
    
    questoes_neuro = [
        ITEM_ENXAQUECA,
        ITEM_NEVOA,
        ITEM_NEUROPATIA + "\n" + ITEM_NEUROPATIA_NOTA,
        ITEM_MUSCULO_ARTICULAR
    ]
    
    for i, questao in enumerate(questoes_neuro, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: PELE
    p = doc.add_paragraph()
    run = p.add_run("PELE (ver exemplos fotográficos no final)")
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=8, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Intensidade"
    
    questoes_pele = [
        ITEM_URTICARIA,
        ITEM_HEMANGIOMAS,
        ITEM_ACNE,
        ITEM_NODULOS,
        ITEM_INCHACO_PELE,
        ITEM_COMICHAO_ANAL,
        ITEM_QUEDA_CABELO
    ]
    
    for i, questao in enumerate(questoes_pele, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: HEMATOLÓGICO
    p = doc.add_paragraph()
    run = p.add_run("HEMATOLÓGICO")
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=4, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Intensidade"
    
    questoes_hemato = [
        ITEM_NEVOES,
        ITEM_HEMORRAGIAS_NARIZ,
        ITEM_MENSTRUACAO
    ]
    
    for i, questao in enumerate(questoes_hemato, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = "_____"
    
    doc.add_paragraph()
    
    # Perguntas sobre agravantes
    p = doc.add_paragraph()
    run = p.add_run("Algum dos sintomas ou queixas listados acima é agravado por:")
    run.bold = True
    
    table = doc.add_table(rows=4, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Fator agravante"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Intensidade"
    
    agravantes = [
        ITEM_ALIMENTOS_HISTAMINA,
        ITEM_PRIVACAO_SONO,
        ITEM_FOME
    ]
    
    for i, item in enumerate(agravantes, 1):
        row = table.rows[i]
        row.cells[0].text = item
        row.cells[1].text = "☐"
        row.cells[2].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: OSSO
    p = doc.add_paragraph()
    run = p.add_run("OSSO")
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=4, cols=3)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Intensidade"
    
    questoes_osso = [
        ITEM_DOR_OSSO,
        ITEM_OSTEOPOROSE,
        ITEM_CINTILOGRAFIA
    ]
    
    for i, questao in enumerate(questoes_osso, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = "_____"
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Escala de saúde
    doc.add_paragraph(ESCALA_SAUDE)
    doc.add_paragraph()
    
    # Pernas inquietas
    doc.add_paragraph(f"{PERGUNTA_PERNAS_INQUIETAS}  Sim___ Não___")
    doc.add_paragraph(PERGUNTA_PERNAS_INQUIETAS_ITENS)
    p = doc.add_paragraph()
    p.add_run(PERGUNTA_PERNAS_INQUIETAS_NOTA).font.size = Pt(9)
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Página de exemplos fotográficos
    p = doc.add_paragraph()
    run = p.add_run("PÁGINA DE EXEMPLOS FOTOGRÁFICOS DA PELE")
    run.bold = True
    run.font.size = Pt(12)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    doc.add_paragraph(FOTOS_ITENS)
    
    # Salvar
    doc.save(caminho_saida)
    return caminho_saida


if __name__ == "__main__":
    os.makedirs("output", exist_ok=True)
    saida = "output/Questionario_Ativacao_Mastocitos_PT.docx"
    criar_questionario1_word(saida)
    print(f"[OK] Questionário 1 gerado: {saida}")
    print("Abra no Word, ajuste se necessário e exporte para PDF!")
