# Questionários de Ativação de Mastócitos

Site interativo para responder questionários de avaliação clínica de síndromes relacionadas a mastócitos.

## 🚀 Funcionalidades

- **Questionário 1**: Ativação de Mastócitos (com escala de intensidade 1-10)
- **Questionário 2**: Síndrome de Liberação de Mediadores (com sistema de pontuação diagnóstica)
- Cálculo automático de resultados
- Interface responsiva e moderna
- Impressão de resultados
- Deploy fácil no Vercel

## 📋 Pré-requisitos

- Node.js 18+ instalado
- npm ou yarn

## 🛠️ Instalação Local

```bash
# Instalar dependências
npm install

# Executar em modo desenvolvimento
npm run dev

# Abrir no navegador
# http://localhost:3000
```

## 🌐 Deploy no Vercel

### Opção 1: Via CLI (Recomendado)

```bash
# Instalar Vercel CLI
npm install -g vercel

# Login no Vercel
vercel login

# Deploy
vercel

# Deploy para produção
vercel --prod
```

### Opção 2: Via GitHub + Vercel Dashboard

1. **Criar repositório Git:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. **Enviar para GitHub:**
   ```bash
   # Criar repositório no GitHub primeiro
   git remote add origin https://github.com/seu-usuario/questionarios-site.git
   git branch -M main
   git push -u origin main
   ```

3. **Deploy no Vercel:**
   - Acesse [vercel.com](https://vercel.com)
   - Clique em "New Project"
   - Importe seu repositório do GitHub
   - Vercel detectará automaticamente Next.js
   - Clique em "Deploy"

### Opção 3: Via Vercel Dashboard (Upload Direto)

1. Acesse [vercel.com](https://vercel.com)
2. Clique em "Add New..." → "Project"
3. Clique em "Deploy from Git" ou arraste a pasta do projeto
4. Vercel fará o deploy automaticamente

## 📱 Estrutura do Projeto

```
questionarios-site/
├── app/
│   ├── page.tsx              # Página inicial
│   ├── questionario1/        # Questionário 1
│   │   └── page.tsx
│   ├── questionario2/        # Questionário 2
│   │   └── page.tsx
│   ├── layout.tsx            # Layout principal
│   └── globals.css           # Estilos globais
├── public/                   # Arquivos públicos
├── package.json             # Dependências
└── next.config.js           # Configuração Next.js
```

## 🎨 Tecnologias Utilizadas

- **Next.js 14** - Framework React
- **TypeScript** - Tipagem estática
- **Tailwind CSS** - Estilização
- **React** - Biblioteca UI

## 📊 Sistemas de Pontuação

### Questionário 1
- Avalia 38 sintomas em 9 categorias
- Escala de intensidade: 1 (muito leve) a 10 (insuportável)
- Calcula: total de sintomas, percentual, intensidade média

### Questionário 2
- Sistema de pontuação diagnóstica
- Cada sintoma vale 0, 1 ou 2 pontos
- Interpretação:
  - **0-8 pontos**: Pontuação baixa
  - **9-13 pontos**: Ativação patológica assumida
  - **14+ pontos**: Diagnóstico clinicamente confirmado

## ⚠️ Aviso Importante

Este site é uma ferramenta de triagem clínica e **NÃO SUBSTITUI** consulta médica profissional. Os resultados devem ser interpretados por um médico especialista.

## 📄 Licença

Para uso médico profissional apenas.

## 🤝 Suporte

Em caso de dúvidas sobre o deploy:
- [Documentação Vercel](https://vercel.com/docs)
- [Documentação Next.js](https://nextjs.org/docs)
