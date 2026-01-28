@echo off
chcp 65001 >nul
color 0A
cls

echo ╔═══════════════════════════════════════════════════════════════╗
echo ║                                                               ║
echo ║          UPLOAD PARA GITHUB - QUESTIONÁRIOS MASTÓCITOS       ║
echo ║                                                               ║
echo ╚═══════════════════════════════════════════════════════════════╝
echo.
echo 📦 Repositório: https://github.com/drsetty/questionarios_mastocitos
echo.
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo.

cd /d "%~dp0"

echo ⏳ Fazendo upload dos arquivos...
echo.

git push -u origin main

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    echo.
    echo ✅ SUCESSO! Arquivos enviados para o GitHub
    echo.
    echo 🌐 Veja seu repositório em:
    echo    https://github.com/drsetty/questionarios_mastocitos
    echo.
    echo 📝 PRÓXIMO PASSO: Deploy no Vercel
    echo    1. Acesse: https://vercel.com/new
    echo    2. Conecte ao GitHub
    echo    3. Selecione: questionarios_mastocitos
    echo    4. Clique em "Deploy"
    echo.
    start https://github.com/drsetty/questionarios_mastocitos
) else (
    echo.
    echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    echo.
    echo ❌ ERRO ao fazer upload
    echo.
    echo 💡 SOLUÇÃO:
    echo.
    echo    Se pediu SENHA, você precisa usar um TOKEN, não a senha normal!
    echo.
    echo    📍 Como criar o token:
    echo       1. Acesse: https://github.com/settings/tokens
    echo       2. Clique em "Generate new token (classic)"
    echo       3. Marque a opção "repo"
    echo       4. Copie o token gerado
    echo       5. Execute este script novamente
    echo       6. Use o TOKEN como senha
    echo.
    start https://github.com/settings/tokens
)

echo.
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo.
pause
