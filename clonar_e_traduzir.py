# -*- coding: utf-8 -*-
"""
Clona PDFs originais preservando layout EXATO e traduz texto EN->PT-BR.
Mantém: posições, fontes, tamanhos, checkboxes, linhas, formatação.
"""
import fitz  # PyMuPDF
import os
import shutil

# Dicionário de traduções EN -> PT-BR (tradução direta palavra-por-palavra quando possível)
TRADUCOES = {
    # Questionário 1 - Traduções exatas
    "MAST CELL ACTIVATION QUESTIONNAIRE": "QUESTIONÁRIO DE ATIVAÇÃO DE MASTÓCITOS",
    "Name:": "Nome:",
    "Birth date:": "Data nascimento:",
    "Date:": "Data:",
    
    # Instruções
    "Answer all of the following symptoms/questions, even if they are only slightly": 
        "Responda a todos os sintomas/perguntas seguintes, mesmo que sejam apenas levemente",
    "bothersome, rarely occurring (for instance, not necessarily present currently but": 
        "incômodos, raros (por exemplo, não necessariamente presentes atualmente mas no passado),",
    "in the past), or may seem not be related to your main problems.":
        "ou possam parecer não relacionados aos seus principais problemas.",
    
    "Do you get colds regularly which then turn into bacterial":
        "Você pega resfriados com frequência que depois evoluem para infecções bacle...",
    "infections such as bronchitis or sinus infections?":
        "A evolução da sua doença tem sido episódica (e/ou com crises)?",
    
    "Has the course of your illness been episodic (and/or with attacks)?": 
        "A evolução da sua doença tem sido episódica (e/ou com crises)?",
    "Have the symptom-free periods become shorter and shorter?":
        "Os períodos sem sintomas têm ficado cada vez mais curtos?",
    
    "Yes___": "Sim___",
    "No___": "Não___",
    
    "If the statement applies to you, check the box and then enter the intensity level on the":
        "Se a afirmação se aplica a você, marque a caixa e indique o nível de intensidade na linha ao",
    "line next to the box. The number should be graded when it was present the last time it":
        "lado da caixa. O número deve refletir a intensidade quando estava presente da última vez que",
    "occurred. If the statement does not apply, do not check the box or enter a number.":
        "ocorreu. Se a afirmação não se aplica, não marque a caixa nem indique um número.",
    
    "Use the range of 1 (very mild) to 10 (unbearable) to reflect the level of your":
        "Use a escala de 1 (muito leve) a 10 (insuportável) para refletir o nível do seu desconforto.",
    "discomfort. Example:": "Exemplo:",
    
    "The following symptoms occur repeatedly or may be constant:":
        "Os seguintes sintomas ocorrem repetidamente ou podem ser constantes:",
    
    "GENERAL HEALTH": "SAÚDE GERAL",
    "Applies": "Aplica-se",
    "Intensity": "Intensidade",
    
    "Significant physical weakness or fatigue doing everyday activities.":
        "Fraqueza física significativa ou fadiga nas atividades do dia a dia.",
    "Extreme fatigue attacks, it can be hard to keep eyes open":
        "Crises de fadiga extrema, pode ser difícil manter os olhos abertos",
    "At times I lose weight despite maintaining my normal diet":
        "Às vezes perco peso apesar de manter minha dieta habitual",
    
    "EYES, EARS, NOSE, MOUTH": "OLHOS, OUVIDOS, NARIZ E BOCA",
    "Ears have ringing or odd sounds": "Zumbidos ou sons estranhos nos ouvidos",
    "Eyes are dry, itchy, red, burning, or feel gritty": 
        "Olhos secos, com coceira, vermelhos, ardência ou sensação de areia",
    "Runny or stuffy nose": "Nariz entupido ou escorrendo",
    "Inflammation or ulcers of the mouth": "Inflamação ou úlceras da boca",
    
    # Adicionar mais traduções conforme necessário...
}


def extrair_e_traduzir_pdf(pdf_original, pdf_saida, traducoes):
    """
    Clona PDF original, extrai texto com coordenadas exatas,
    cobre com branco e insere tradução nas mesmas posições.
    """
    # Copiar original para saída
    if os.path.exists(pdf_saida):
        os.remove(pdf_saida)
    shutil.copy2(pdf_original, pdf_saida)
    
    doc = fitz.open(pdf_saida)
    
    for num_pag, pagina in enumerate(doc):
        # Extrair todos os blocos de texto com coordenadas
        blocos = pagina.get_text("dict", flags=fitz.TEXT_PRESERVE_WHITESPACE)
        
        modificacoes = []  # Lista de (bbox, texto_original, texto_traduzido, fonte, tamanho)
        
        # Coletar todas as modificações necessárias
        for bloco in blocos.get("blocks", []):
            if bloco.get("type") == 0:  # Bloco de texto
                for linha in bloco.get("lines", []):
                    for span in linha.get("spans", []):
                        texto_orig = span.get("text", "").strip()
                        bbox = span.get("bbox")
                        fonte = span.get("font", "Helvetica")
                        tamanho = span.get("size", 10)
                        
                        # Verificar se existe tradução
                        if texto_orig in traducoes:
                            texto_trad = traducoes[texto_orig]
                            modificacoes.append((bbox, texto_orig, texto_trad, fonte, tamanho))
        
        # Aplicar modificações: cobrir com branco e inserir tradução
        for bbox, orig, trad, fonte, tam in modificacoes:
            # Cobrir texto original com retângulo branco
            rect = fitz.Rect(bbox)
            pagina.draw_rect(rect, color=(1, 1, 1), fill=(1, 1, 1))
            
            # Inserir texto traduzido nas mesmas coordenadas
            # Ajustar posição Y para baseline
            try:
                pagina.insert_text(
                    (bbox[0], bbox[3] - 2),  # x, y (baseline)
                    trad,
                    fontname="helv",  # Usar Helvetica por compatibilidade
                    fontsize=tam,
                    color=(0, 0, 0)
                )
            except Exception as e:
                print(f"Erro ao inserir texto '{trad}': {e}")
    
    # Salvar com incremento
    doc.saveIncr()
    doc.close()
    return pdf_saida


def main():
    os.makedirs("output", exist_ok=True)
    
    # PDF 1
    pdf1_orig = r"c:\Users\leona\OneDrive\Área de Trabalho\MAST CELL ACTIVATION QUESTIONNAIRE.pdf"
    pdf1_saida = "output/Questionario_Ativacao_Mastocitos_PT.pdf"
    
    print("Clonando e traduzindo Questionário 1...")
    try:
        extrair_e_traduzir_pdf(pdf1_orig, pdf1_saida, TRADUCOES)
        print(f"[OK] {pdf1_saida}")
    except Exception as e:
        print(f"[ERRO] Q1: {e}")
    
    print("\n[CONCLUÍDO]")


if __name__ == "__main__":
    main()
