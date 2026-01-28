# 🏥 Questionários de Mastócitos

Site interativo para responder questionários médicos de avaliação de síndromes relacionadas a mastócitos.

## 🌐 Demo Online

🔗 **[Ver Site ao Vivo](https://questionarios-mastocitos.vercel.app)** _(após deploy)_

## 📋 Funcionalidades

### Questionário 1: Ativação de Mastócitos
- ✅ 38 sintomas distribuídos em 9 categorias
- ✅ Escala de intensidade de 1 a 10
- ✅ Cálculo automático de estatísticas:
  - Total de sintomas marcados
  - Percentual do total
  - Intensidade total somada
  - Intensidade média

### Questionário 2: Síndrome de Liberação de Mediadores
- ✅ Sistema de pontuação diagnóstica
- ✅ Interpretação automática dos resultados:
  - **0-8 pontos**: Pontuação baixa
  - **9-13 pontos**: Ativação patológica assumida
  - **14+ pontos**: Diagnóstico clinicamente confirmado
- ✅ Múltiplas categorias de sintomas
- ✅ Perguntas gerais e histórico

## 🚀 Tecnologias

- **Next.js 14** - Framework React
- **TypeScript** - Tipagem estática
- **Tailwind CSS** - Estilização moderna
- **Vercel** - Hospedagem e deploy

## 📱 Características

- 📱 **Responsivo** - Funciona em celular, tablet e desktop
- 🎨 **Interface moderna** - Design limpo e intuitivo
- 🖨️ **Impressão** - Resultados podem ser impressos
- 🔒 **Privacidade** - Nenhum dado é armazenado (tudo no navegador)
- ⚡ **Rápido** - Cálculos instantâneos em tempo real
- ♿ **Acessível** - Seguindo boas práticas de acessibilidade

## 💻 Instalação Local

```bash
# Instalar dependências
npm install

# Executar em modo desenvolvimento
npm run dev

# Abrir no navegador
http://localhost:3000
```

## 📦 Deploy

### Deploy no Vercel (Recomendado)

1. Fork ou clone este repositório
2. Acesse [vercel.com](https://vercel.com)
3. Clique em "New Project"
4. Importe este repositório
5. Clique em "Deploy"
6. ✅ Pronto! Site no ar em 2-3 minutos

## 📄 Estrutura do Projeto

```
questionarios-site/
├── app/
│   ├── page.tsx                    # Página inicial
│   ├── questionario1/page.tsx      # Questionário 1
│   ├── questionario2/page.tsx      # Questionário 2
│   ├── layout.tsx                  # Layout principal
│   └── globals.css                 # Estilos globais
├── public/                         # Arquivos públicos
├── package.json                    # Dependências
└── README.md                       # Este arquivo
```

## ⚠️ Aviso Médico

Este site é uma **ferramenta de triagem clínica** e:

- ❌ **NÃO substitui** consulta médica profissional
- ❌ **NÃO fornece** diagnósticos definitivos
- ✅ **DEVE** ser interpretado por médico especialista
- ✅ **É** apenas para uso médico profissional

## 🤝 Contribuindo

Contribuições são bem-vindas! Para mudanças importantes:

1. Faça um Fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request

## 📝 Licença

Este projeto é para uso médico profissional. Todos os direitos reservados.

## 📧 Contato

Para dúvidas ou sugestões, abra uma [issue](https://github.com/drsetty/questionarios_mastocitos/issues) no GitHub.

---

**Desenvolvido com ❤️ para profissionais de saúde**
