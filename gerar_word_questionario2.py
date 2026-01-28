# -*- coding: utf-8 -*-
"""Gera Questionário 2 em Word (.docx) com layout perfeito e editável."""
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from textos_questionario2_pt import *
import os

def criar_questionario2_word(caminho_saida):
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
    run = titulo.add_run("QUESTIONÁRIO SÍNDROME DE LIBERAÇÃO DE MEDIADORES DOS MASTÓCITOS")
    run.bold = True
    run.font.size = Pt(13)
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # CABEÇALHO
    doc.add_paragraph("Nome do paciente: ____________________________  Data: _______________")
    doc.add_paragraph("Idade: ____  Data de nascimento: _______________")
    doc.add_paragraph()
    
    # INSTRUÇÕES
    doc.add_paragraph(INSTRUCOES_1)
    doc.add_paragraph(INSTRUCOES_2 + " " + INSTRUCOES_3)
    doc.add_paragraph(ESCALA_1_10)
    doc.add_paragraph()
    
    # SEÇÃO: CONSTITUCIONAL
    p = doc.add_paragraph()
    run = p.add_run("CONSTITUCIONAL")
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=4, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Pontuação"
    hdr_cells[3].text = "Intensidade"
    
    questoes_const = [
        (ITEM_DEBILIDADE, "1"),
        (ITEM_FADIGA_CRISES, "1"),
        (ITEM_PESO, "1")
    ]
    
    for i, (questao, pont) in enumerate(questoes_const, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = pont
        row.cells[3].text = "_____"
    
    doc.add_paragraph()
    
    # Agravantes
    p = doc.add_paragraph()
    run = p.add_run("Queixas de qualquer tipo, incluindo as abaixo, são agravadas por:")
    run.font.size = Pt(10)
    
    table = doc.add_table(rows=9, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Fator agravante"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Pontuação"
    hdr_cells[3].text = "Intensidade"
    
    agravantes = [
        (ITEM_PRIVACAO_SONO, "1"),
        (ITEM_FOME, "1"),
        (ITEM_ALIMENTOS_HISTAMINA, "1"),
        (ITEM_ALCOOL, "0"),
        (ITEM_ESFORCO, "0"),
        (ITEM_CALOR, "0"),
        (ITEM_FRIO, "0"),
        (ITEM_STRESS, "0")
    ]
    
    for i, (item, pont) in enumerate(agravantes, 1):
        row = table.rows[i]
        row.cells[0].text = item
        row.cells[1].text = "☐"
        row.cells[2].text = pont
        row.cells[3].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: OLHOS/OUVIDOS/NARIZ/BOCA
    p = doc.add_paragraph()
    run = p.add_run("OLHOS/OUVIDOS/NARIZ/BOCA")
    run.bold = True
    run.font.size = Pt(11)
    
    doc.add_paragraph(SINTOMAS_REPETIDOS)
    
    table = doc.add_table(rows=5, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Pontuação"
    hdr_cells[3].text = "Intensidade"
    
    questoes_olhos = [
        (ITEM_OUVIDOS, ""),
        (ITEM_OLHOS, ""),
        (ITEM_NARIZ, ""),
        (ITEM_BOCA, "")
    ]
    
    for i, (questao, pont) in enumerate(questoes_olhos, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = pont
        row.cells[3].text = "_____"
    
    doc.add_paragraph(SCORE_1)
    doc.add_paragraph()
    
    # SEÇÃO: TÓRAX E CORAÇÃO
    p = doc.add_paragraph()
    run = p.add_run("TÓRAX E CORAÇÃO")
    run.bold = True
    run.font.size = Pt(11)
    
    doc.add_paragraph(SINTOMAS_REPETIDOS)
    
    table = doc.add_table(rows=7, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Pontuação"
    hdr_cells[3].text = "Intensidade"
    
    questoes_torax = [
        (ITEM_DOR_TORAX, "1"),
        (ITEM_PALPITACOES, "1"),
        (ITEM_FLUSHING, "2"),
        (ITEM_AFRONTAMENTOS, "2"),
        (ITEM_TONTURA, ""),
        (ITEM_PA, "")
    ]
    
    for i, (questao, pont) in enumerate(questoes_torax, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = pont
        row.cells[3].text = "_____"
    
    doc.add_paragraph(SCORE_2)
    doc.add_paragraph(ITEM_RELOGIO)
    doc.add_paragraph()
    
    # SEÇÃO: PULMÕES
    p = doc.add_paragraph()
    run = p.add_run("PULMÕES")
    run.bold = True
    run.font.size = Pt(11)
    
    doc.add_paragraph(SINTOMAS_REPETIDOS)
    
    table = doc.add_table(rows=4, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Pontuação"
    hdr_cells[3].text = "Intensidade"
    
    questoes_pulmoes = [
        (ITEM_TOSSE, ""),
        (ITEM_FALTA_AR, ""),
        (ITEM_ASMA, "")
    ]
    
    for i, (questao, pont) in enumerate(questoes_pulmoes, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = pont
        row.cells[3].text = "_____"
    
    doc.add_paragraph(SCORE_1_PULMOES)
    doc.add_paragraph()
    
    # SEÇÃO: ABDÔMEN
    p = doc.add_paragraph()
    run = p.add_run("ABDÔMEN")
    run.bold = True
    run.font.size = Pt(11)
    
    doc.add_paragraph(SINTOMAS_REPETIDOS)
    
    table = doc.add_table(rows=8, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Pontuação"
    hdr_cells[3].text = "Intensidade"
    
    questoes_abdomen = [
        (ITEM_NAUSEAS, "1"),
        (ITEM_DOR_ABDOMEN, "1"),
        (ITEM_DOR_ARDOR, "1"),
        (ITEM_DOR_CRAMPAS, "1"),
        (ITEM_DIARREIA, "1"),
        (ITEM_INCHACO, "1"),
        (ITEM_ADESOES, "")
    ]
    
    for i, (questao, pont) in enumerate(questoes_abdomen, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = pont
        row.cells[3].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: URINA/PELVE
    p = doc.add_paragraph()
    run = p.add_run("URINA/PELVE")
    run.bold = True
    run.font.size = Pt(11)
    
    doc.add_paragraph(SINTOMAS_REPETIDOS)
    
    table = doc.add_table(rows=3, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Pontuação"
    hdr_cells[3].text = "Intensidade"
    
    questoes_urina = [
        (ITEM_BEXIGA + "\n" + ITEM_BEXIGA_NOTA, "1"),
        (ITEM_SEM_MEDICO, "")
    ]
    
    for i, (questao, pont) in enumerate(questoes_urina, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = pont
        row.cells[3].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: NEUROLÓGICO
    p = doc.add_paragraph()
    run = p.add_run("NEUROLÓGICO")
    run.bold = True
    run.font.size = Pt(11)
    
    doc.add_paragraph(SINTOMAS_REPETIDOS)
    
    table = doc.add_table(rows=4, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Pontuação"
    hdr_cells[3].text = "Intensidade"
    
    questoes_neuro = [
        (ITEM_CEFALEIAS, "1"),
        (ITEM_NEVOA, "1"),
        (ITEM_NEUROPATIA, "1")
    ]
    
    for i, (questao, pont) in enumerate(questoes_neuro, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = pont
        row.cells[3].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: PELE
    p = doc.add_paragraph()
    run = p.add_run("PELE (ver última página para exemplos fotográficos)")
    run.bold = True
    run.font.size = Pt(11)
    
    doc.add_paragraph(SINTOMAS_REPETIDOS)
    
    table = doc.add_table(rows=8, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Pontuação"
    hdr_cells[3].text = "Intensidade"
    
    questoes_pele = [
        (ITEM_URTICARIA, "1"),
        (ITEM_COMICHAO, "0"),
        (ITEM_ACNE, "1"),
        (ITEM_COMICHAO_ANAL, "1"),
        (ITEM_INCHACO_PELE, "1"),
        (ITEM_MANCHAS, "2"),
        (ITEM_HEMANGIOMAS, "1")
    ]
    
    for i, (questao, pont) in enumerate(questoes_pele, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = pont
        row.cells[3].text = "_____"
    
    doc.add_paragraph()
    
    # SEÇÃO: HEMATOLÓGICO
    p = doc.add_paragraph()
    run = p.add_run("HEMATOLÓGICO")
    run.bold = True
    run.font.size = Pt(11)
    
    doc.add_paragraph(SINTOMAS_REPETIDOS)
    
    doc.add_paragraph(ITEM_NEVOES + "  ☐ _____")
    doc.add_paragraph("e/ou")
    doc.add_paragraph(ITEM_HEMORRAGIAS_NARIZ + "  ☐ _____")
    doc.add_paragraph("e/ou")
    doc.add_paragraph(ITEM_MENSTRUACAO + "  ☐ _____")
    doc.add_paragraph(SCORE_1_HEMA)
    doc.add_paragraph()
    
    # SEÇÃO: OSSO
    p = doc.add_paragraph()
    run = p.add_run("OSSO")
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=4, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Sintoma/Questão"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Pontuação"
    hdr_cells[3].text = "Intensidade"
    
    questoes_osso = [
        (ITEM_DOR_OSSO, "1"),
        (ITEM_OSTEOPOROSE, ""),
        (ITEM_CINTILOGRAFIA, "")
    ]
    
    for i, (questao, pont) in enumerate(questoes_osso, 1):
        row = table.rows[i]
        row.cells[0].text = questao
        row.cells[1].text = "☐"
        row.cells[2].text = pont
        row.cells[3].text = "_____"
    
    doc.add_paragraph(SCORE_1_OSSEO)
    doc.add_paragraph()
    doc.add_paragraph()
    
    # PERGUNTAS GERAIS
    p = doc.add_paragraph()
    run = p.add_run(PERGUNTAS_GERAIS)
    run.bold = True
    run.font.size = Pt(11)
    
    table = doc.add_table(rows=6, cols=4)
    table.style = 'Light Grid Accent 1'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Pergunta"
    hdr_cells[1].text = "Aplica-se"
    hdr_cells[2].text = "Pontuação"
    hdr_cells[3].text = "Resposta"
    
    perguntas_gerais = [
        (PERGUNTA_FRIOS, "1", "Sim___ Não___"),
        (PERGUNTA_EPISODICO, "1", "Sim___ Não___"),
        (PERGUNTA_PERIODOS, "1", "Sim___ Não___"),
        (PERGUNTA_ANTIHISTAMINICOS, "1", "Sim___ Não___"),
        (PERGUNTA_INICIO, "", "")
    ]
    
    for i, (pergunta, pont, resp) in enumerate(perguntas_gerais, 1):
        row = table.rows[i]
        row.cells[0].text = pergunta
        row.cells[1].text = "☐"
        row.cells[2].text = pont
        row.cells[3].text = resp
    
    doc.add_paragraph()
    doc.add_paragraph(SE_SIM_EVENTOS)
    doc.add_paragraph("_" * 80)
    doc.add_paragraph()
    
    doc.add_paragraph(PERGUNTA_FAMILIA + "  ☐")
    doc.add_paragraph(LISTA_FAMILIARES)
    doc.add_paragraph("_" * 80)
    doc.add_paragraph()
    
    doc.add_paragraph(LISTA_MEDICAMENTOS)
    for _ in range(4):
        doc.add_paragraph("_" * 80)
    doc.add_paragraph()
    
    doc.add_paragraph(ALERGIAS_MEDICAMENTOS)
    doc.add_paragraph("_" * 80)
    doc.add_paragraph("_" * 80)
    doc.add_paragraph()
    
    doc.add_paragraph(ALERGIAS_ALIMENTOS)
    doc.add_paragraph("_" * 80)
    doc.add_paragraph()
    
    doc.add_paragraph(REACOES_AMBIENTAIS)
    doc.add_paragraph("_" * 80)
    doc.add_paragraph()
    
    doc.add_paragraph(EXPOSICAO_BOLOR)
    doc.add_paragraph("_" * 80)
    doc.add_paragraph()
    
    doc.add_paragraph(HISTORIAL_CARRAÇA)
    doc.add_paragraph("_" * 80)
    doc.add_paragraph()
    
    doc.add_paragraph(PESO_ALTURA)
    doc.add_paragraph()
    doc.add_paragraph()
    
    # FOTOS
    p = doc.add_paragraph()
    run = p.add_run(FOTOS_PELE_TITULO)
    run.bold = True
    run.font.size = Pt(12)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    doc.add_paragraph(FOTOS_ITENS)
    doc.add_paragraph()
    doc.add_paragraph()
    
    # DADOS LABORATORIAIS (simplificado)
    p = doc.add_paragraph()
    run = p.add_run(DADOS_LABORATORIAIS)
    run.bold = True
    run.font.size = Pt(12)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph(LAB_INTRO)
    doc.add_paragraph()
    
    # Lista simplificada de testes laboratoriais
    doc.add_paragraph("☐ " + LAB_HIPERBILI)
    doc.add_paragraph("☐ Aumento das transaminases")
    doc.add_paragraph("☐ " + LAB_HIPERCOL)
    doc.add_paragraph("☐ " + LAB_AUTOANTICORPOS)
    doc.add_paragraph()
    
    doc.add_paragraph("Mediadores dos mastócitos:")
    doc.add_paragraph("☐ Triptase: Normal ___ Marginal ___ >2x limite ___")
    doc.add_paragraph("☐ Histamina: Normal ___ Marginal ___ >2x limite ___")
    doc.add_paragraph("☐ Prostaglandina D2: Normal ___ Marginal ___ >2x limite ___")
    doc.add_paragraph("☐ Leucotrieno E-4: Normal ___ Marginal ___ 10x ___ >10x ___")
    doc.add_paragraph("☐ N-metilhistamina: Normal ___ Marginal ___ 10x ___ >10x ___")
    doc.add_paragraph()
    doc.add_paragraph()
    
    # DIAGNÓSTICO
    p = doc.add_paragraph()
    run = p.add_run("DIAGNÓSTICO")
    run.bold = True
    run.font.size = Pt(12)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph(DIAG_DIF_TITULO)
    doc.add_paragraph()
    doc.add_paragraph(SOMA_9_13)
    doc.add_paragraph(SOMA_14)
    doc.add_paragraph()
    doc.add_paragraph("Soma de pontos: ______")
    doc.add_paragraph("Diagnóstico: síndrome de liberação de mediadores dos mastócitos  ☐")
    
    # Salvar
    doc.save(caminho_saida)
    return caminho_saida


if __name__ == "__main__":
    os.makedirs("output", exist_ok=True)
    saida = "output/Questionario_Sindrome_Liberacao_Mediadores_Mastocitos_PT.docx"
    criar_questionario2_word(saida)
    print(f"[OK] Questionário 2 gerado: {saida}")
    print("Abra no Word, ajuste se necessário e exporte para PDF!")
