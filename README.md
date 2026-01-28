# Questionários de Mastócitos em Português (pt-BR)

Tradução integral dos questionários médicos para português do Brasil e geração de PDFs para download e impressão.

## Ficheiros gerados

- **Questionário de Ativação de Mastócitos** (6 páginas) → `output/Questionario_Ativacao_Mastocitos_PT.pdf`
- **Questionário Síndrome de Libertação de Mediadores dos Mastócitos** (8 páginas) → `output/Questionario_Sindrome_Liberacao_Mediadores_Mastocitos_PT.pdf`

## Como gerar os PDFs

1. Instalar dependências:
   ```
   pip install -r requirements.txt
   ```

2. Executar o script principal:
   ```
   python traducao.py
   ```

Os PDFs são criados na pasta `output/` e estão prontos para abrir, guardar e imprimir.

## Estrutura do projeto

- `textos_questionario1_pt.py` – Textos em português do questionário de ativação
- `textos_questionario2_pt.py` – Textos em português do questionário de síndrome de mediadores
- `gerar_pdf_questionario1.py` – Geração do PDF do questionário 1
- `gerar_pdf_questionario2.py` – Geração do PDF do questionário 2
- `traducao.py` – Script principal que gera ambos os PDFs
