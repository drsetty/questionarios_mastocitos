# 🚀 Guia de Deploy no Vercel - Passo a Passo

## Método 1: Deploy via Vercel Dashboard (MAIS FÁCIL)

### Passo 1: Preparar o projeto
```bash
# Na pasta questionarios-site
# Certifique-se de que as dependências estão instaladas
npm install
```

### Passo 2: Criar conta no Vercel
1. Acesse [vercel.com](https://vercel.com/signup)
2. Crie uma conta (pode usar GitHub, GitLab ou email)

### Passo 3: Deploy direto
1. Acesse [vercel.com/new](https://vercel.com/new)
2. Clique em "Browse" ou arraste a pasta `questionarios-site`
3. Vercel detectará automaticamente que é um projeto Next.js
4. Clique em **"Deploy"**
5. Aguarde 2-3 minutos
6. ✅ Pronto! Vercel mostrará a URL do seu site (ex: https://questionarios-site.vercel.app)

---

## Método 2: Deploy via CLI (Para desenvolvedores)

### Passo 1: Instalar Vercel CLI
```bash
npm install -g vercel
```

### Passo 2: Login
```bash
vercel login
```
(Siga as instruções no navegador)

### Passo 3: Deploy
```bash
# Na pasta questionarios-site
cd "c:\Users\leona\OneDrive\Área de Trabalho\questionarioi\questionarios-site"

# Primeiro deploy (preview)
vercel

# Deploy para produção
vercel --prod
```

---

## Método 3: Deploy via GitHub (Automático)

### Passo 1: Criar repositório Git
```bash
cd "c:\Users\leona\OneDrive\Área de Trabalho\questionarioi\questionarios-site"
git init
git add .
git commit -m "Site de questionários de mastócitos"
```

### Passo 2: Criar repositório no GitHub
1. Acesse [github.com/new](https://github.com/new)
2. Nome: `questionarios-mastocitos`
3. Deixe público ou privado
4. Clique em "Create repository"

### Passo 3: Enviar para GitHub
```bash
git remote add origin https://github.com/SEU-USUARIO/questionarios-mastocitos.git
git branch -M main
git push -u origin main
```

### Passo 4: Conectar Vercel ao GitHub
1. Acesse [vercel.com/new](https://vercel.com/new)
2. Clique em "Import Git Repository"
3. Selecione seu repositório `questionarios-mastocitos`
4. Clique em "Import"
5. Vercel configurará automaticamente
6. Clique em "Deploy"

**Vantagem:** Toda vez que você fizer push para o GitHub, o Vercel atualizará automaticamente o site!

---

## 🎯 Após o Deploy

Você receberá uma URL como:
- `https://questionarios-site.vercel.app`
- `https://questionarios-mastocitos.vercel.app`

### Personalizar domínio (Opcional)
1. No dashboard da Vercel, clique em seu projeto
2. Vá em "Settings" → "Domains"
3. Adicione seu domínio personalizado (ex: questionarios.suaempresa.com.br)

---

## ✅ Checklist Pré-Deploy

- [ ] Dependências instaladas (`npm install` executado)
- [ ] Projeto funciona localmente (`npm run dev`)
- [ ] Conta no Vercel criada
- [ ] Escolheu o método de deploy (Dashboard, CLI ou GitHub)

---

## 🆘 Problemas Comuns

### Erro: "Build failed"
- Verifique se `npm run build` funciona localmente
- Veja os logs no dashboard da Vercel

### Erro: "Module not found"
- Execute `npm install` novamente
- Verifique se `package.json` está correto

### Site não carrega
- Aguarde alguns minutos (pode demorar na primeira vez)
- Verifique o status no dashboard da Vercel
- Limpe cache do navegador (Ctrl+F5)

---

## 📞 Suporte

- [Documentação Vercel](https://vercel.com/docs)
- [Fórum Vercel](https://github.com/vercel/vercel/discussions)
- [Status Vercel](https://www.vercel-status.com/)
