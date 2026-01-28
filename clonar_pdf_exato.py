# -*- coding: utf-8 -*-
"""
Clona PDF original EXATAMENTE: extrai todos elementos (texto, formas, linhas)
com coordenadas, fontes e tamanhos precisos, e recria idêntico em PT-BR.
"""
import fitz  # PyMuPDF
import os

# Mapeamento completo EN -> PT-BR (mantendo comprimento similar quando possível)
TRADUCOES = {
    "MAST CELL ACTIVATION QUESTIONNAIRE": "QUESTIONARIO DE ATIVACAO DE MASTOCITOS",
    "Name:": "Nome:",
    "Birth date:": "Data nascimento:",
    "Date:": "Data:",
    "Answer all of the following symptoms/questions, even if they are only slightly": 
        "Responda a todos os sintomas/perguntas seguintes, mesmo que sejam apenas levemente",
    "bothersome, rarely occurring (for instance, not necessarily present currently but": 
        "incomodos, raros (por exemplo, nao necessariamente presentes atualmente mas",
    "in the past), or may seem not be related to your main problems.":
        "no passado), ou possam parecer nao relacionados aos seus principais problemas.",
    "Do you get colds regularly which then turn into bacterial":
        "Voce pega resfriados com frequencia que depois evoluem para infeccoes bacterianas",
    "infections such as bronchitis or sinus infections? …………Yes___  No___":
        "como bronquite ou sinusite? ………………………………Sim___ Nao___",
    "Has the course of your illness been episodic (and/or with attacks)? ...Yes___  No___":
        "A evolucao da sua doenca tem sido episodica (e/ou com crises)? ...Sim___ Nao___",
    "Have the symptom-free periods become shorter and shorter? ………Yes___  No___":
        "Os periodos sem sintomas tem ficado cada vez mais curtos? ……Sim___ Nao___",
    "If the statement applies to you, check the box and then enter the intensity level on the":
        "Se a afirmacao se aplica a voce, marque a caixa e indique o nivel de intensidade na",
    "line next to the box. The number should be graded when it was present the last time it":
        "linha ao lado da caixa. O numero deve refletir a intensidade quando estava presente da ultima vez",
    "occurred. If the statement does not apply, do not check the box or enter a number.":
        "que ocorreu. Se a afirmacao nao se aplica, nao marque a caixa nem indique um numero.",
    "Use the range of 1 (very mild) to 10 (unbearable) to reflect the level of your":
        "Use a escala de 1 (muito leve) a 10 (insuportavel) para refletir o nivel do seu",
    "discomfort.  Example:": "desconforto. Exemplo:",
    "The following symptoms occur repeatedly or may be constant:":
        "Os seguintes sintomas ocorrem repetidamente ou podem ser constantes:",
    "GENERAL HEALTH": "SAUDE GERAL",
    "Applies": "Aplica-se",
    "Intensity": "Intensidade",
    "Significant physical weakness or fatigue doing everyday activities.":
        "Fraqueza fisica significativa ou fadiga nas atividades do dia a dia.",
    "Extreme fatigue attacks, it can be hard to keep eyes open":
        "Crises de fadiga extrema, pode ser dificil manter os olhos abertos",
    "At times I lose weight despite maintaining my normal diet":
        "As vezes perco peso apesar de manter minha dieta habitual",
    "EYES, EARS, NOSE, MOUTH": "OLHOS, OUVIDOS, NARIZ E BOCA",
    "Ears have ringing or odd sounds": "Zumbidos ou sons estranhos nos ouvidos",
    "Eyes are dry, itchy, red, burning, or feel gritty":
        "Olhos secos, coceira, vermelhos, ardencia ou sensacao de areia",
    "Runny or stuffy nose": "Nariz entupido ou escorrendo",
    "Inflammation or ulcers of the mouth": "Inflamacao ou ulceras da boca",
    # Adicionar TODAS as outras traduções...
}


def clonar_pdf_traduzido(pdf_original, pdf_saida):
    """
    Abre PDF original, extrai estrutura completa e recria idêntico em PT-BR.
    """
    doc_orig = fitz.open(pdf_original)
    doc_novo = fitz.open()  # Novo documento vazio
    
    for num_pag, pag_orig in enumerate(doc_orig):
        # Criar nova página com mesmo tamanho
        pag_nova = doc_novo.new_page(width=pag_orig.rect.width, height=pag_orig.rect.height)
        
        # Copiar TODOS os desenhos (linhas, retângulos, checkboxes)
        desenhos = pag_orig.get_drawings()
        for desenho in desenhos:
            # Recriar cada forma na página nova
            for item in desenho.get("items", []):
                if item[0] == "re":  # Retângulo
                    rect = item[1]
                    pag_nova.draw_rect(rect, color=desenho.get("color"), fill=desenho.get("fill"))
                elif item[0] == "l":  # Linha
                    p1, p2 = item[1], item[2]
                    pag_nova.draw_line(p1, p2, color=desenho.get("color"))
        
        # Extrair e copiar texto com traduções
        blocos = pag_orig.get_text("dict", flags=fitz.TEXT_PRESERVE_WHITESPACE)
        
        for bloco in blocos.get("blocks", []):
            if bloco.get("type") == 0:  # Texto
                for linha in bloco.get("lines", []):
                    for span in linha.get("spans", []):
                        texto_orig = span.get("text", "")
                        bbox = span.get("bbox")
                        fonte = span.get("font", "Times-Roman")
                        tamanho = span.get("size", 10)
                        cor = span.get("color", 0)  # Preto
                        
                        # Traduzir ou manter original
                        texto_final = TRADUCOES.get(texto_orig, texto_orig)
                        
                        # Inserir texto na mesma posição
                        try:
                            # Tentar usar a fonte original
                            pag_nova.insert_text(
                                (bbox[0], bbox[3] - 2),
                                texto_final,
                                fontname=fonte,
                                fontsize=tamanho,
                                color=(cor, cor, cor) if isinstance(cor, (int, float)) else cor
                            )
                        except:
                            # Fallback para Helvetica se fonte não disponível
                            pag_nova.insert_text(
                                (bbox[0], bbox[3] - 2),
                                texto_final,
                                fontname="helv",
                                fontsize=tamanho,
                                color=(0, 0, 0)
                            )
    
    doc_novo.save(pdf_saida)
    doc_orig.close()
    doc_novo.close()
    return pdf_saida


if __name__ == "__main__":
    os.makedirs("output", exist_ok=True)
    
    pdf1 = r"c:\Users\leona\OneDrive\Área de Trabalho\MAST CELL ACTIVATION QUESTIONNAIRE.pdf"
    saida1 = "output/Questionario_Ativacao_Mastocitos_PT.pdf"
    
    print("Clonando estrutura do PDF original...")
    clonar_pdf_traduzido(pdf1, saida1)
    print(f"[OK] Gerado: {saida1}")
