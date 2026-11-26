@echo off
setlocal EnableDelayedExpansion
chcp 65001 >nul
title Sincronizador Git Automático

:: Garante que o script rode a partir da pasta onde ele está localizado
cd /d "%~dp0"

echo ======================================================
echo           SINCRONIZADOR GIT AUTOMATICO
echo ======================================================
echo Pasta atual: %CD%
echo.

:: 1. Verifica se o Git esta instalado
where git >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERRO] O Git nao foi encontrado no seu computador!
    echo Instale o Git ou adicione-o ao PATH do Windows.
    echo.
    pause
    exit /b
)

:: 2. Verifica se a pasta atual eh um repositorio Git
git rev-parse --is-inside-work-tree >nul 2>nul
if %errorlevel% neq 0 (
    goto :INICIALIZAR_REPOSITORIO
)
goto :VERIFICAR_REMOTE

:INICIALIZAR_REPOSITORIO
echo [AVISO] Esta pasta ainda nao e um repositorio Git.
set "INICIAR="
set /p INICIAR="Deseja inicializar o Git nesta pasta agora? (S/N): "
if /i not "%INICIAR%"=="S" (
    echo Operacao cancelada.
    echo.
    pause
    exit /b
)

echo.
git init
git branch -M main
echo [OK] Repositorio Git inicializado com branch 'main'!
echo.

:VERIFICAR_REMOTE
:: Verifica se ja existe um repositorio remoto (origin) configurado
set "TEM_ORIGIN="
for /f "tokens=*" %%A in ('git remote get-url origin 2^>nul') do set "TEM_ORIGIN=%%A"

if "!TEM_ORIGIN!"=="" (
    echo.
    echo ======================================================
    echo  [AVISO] Nenhum link do GitHub configurado nesta pasta!
    echo ======================================================
    set "REPO_URL="
    set /p REPO_URL="Cole a URL do seu repositorio no GitHub (ou aperte ENTER para salvar apenas no PC): "
    if not "!REPO_URL!"=="" (
        git remote remove origin >nul 2>nul
        git remote add origin !REPO_URL!
        echo [OK] Repositorio remoto conectado com sucesso: !REPO_URL!
        set "TEM_ORIGIN=!REPO_URL!"
    ) else (
        echo [INFO] As alteracoes serao salvas apenas no seu computador.
    )
    echo.
)

:: 3. Garante que exista um .gitignore basico caso nao exista
if not exist ".gitignore" (
    echo Criando arquivo .gitignore basico...
    (
        echo venv/
        echo .venv/
        echo env/
        echo __pycache__/
        echo *.py[cod]
        echo .vscode/
        echo .idea/
        echo .qodo/
        echo *.log
        echo .env
    ) > .gitignore
    echo [OK] .gitignore criado com sucesso!
)

:: Limpa lock pendente do git se houver
if exist ".git\index.lock" del /f /q ".git\index.lock" >nul 2>nul

:: 4. Exibe status dos arquivos
echo.
echo ---------------- Status dos Arquivos ----------------
git status -s
echo -----------------------------------------------------
echo.

:: 5. Solicita mensagem do commit (ou usa data/hora automatica)
set "MSG_COMMIT="
set /p MSG_COMMIT="Digite a mensagem do commit (ou aperte ENTER para mensagem automatica): "
if "!MSG_COMMIT!"=="" (
    set "MSG_COMMIT=Atualizacao automatica em %date% %time%"
)

:: 6. Adiciona os arquivos
echo.
echo [1/3] Preparando arquivos (git add .)...
git add .

:: 7. Faz o commit
echo [2/3] Criando ponto de salvamento (commit)...
git commit -m "!MSG_COMMIT!"
if %errorlevel% neq 0 (
    echo [INFO] Nenhuma nova alteracao para salvar no commit.
)

:: 8. Envio para o GitHub (Push)
if "!TEM_ORIGIN!"=="" (
    for /f "tokens=*" %%A in ('git remote get-url origin 2^>nul') do set "TEM_ORIGIN=%%A"
)

if "!TEM_ORIGIN!"=="" (
    echo.
    echo [OK] Alteracoes salvas localmente no computador!
    echo Para subir ao GitHub no futuro, basta abrir este script e colar o link.
    echo.
    pause
    exit /b
)

for /f "tokens=*" %%B in ('git branch --show-current') do set "CURRENT_BRANCH=%%B"
if "!CURRENT_BRANCH!"=="" set "CURRENT_BRANCH=main"

echo.
echo [3/3] Enviando para o GitHub (git push -u origin !CURRENT_BRANCH!)...
git push -u origin !CURRENT_BRANCH!

if %errorlevel% equ 0 (
    echo.
    echo ======================================================
    echo     [SUCESSO] Repositorio sincronizado no GitHub!
    echo ======================================================
) else (
    echo.
    echo ======================================================
    echo     [ATENCAO] Nao foi possivel enviar para o GitHub.
    echo Se o repositorio no GitHub for novo e tiver README proprio,
    echo pode ser necessario fazer 'git pull origin !CURRENT_BRANCH! --allow-unrelated-histories'.
    echo ======================================================
)

echo.
pause
