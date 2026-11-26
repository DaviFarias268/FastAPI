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
goto :VERIFICAR_GITIGNORE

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
set "REPO_URL="
set /p REPO_URL="Cole a URL do seu repositorio no GitHub (ou aperte ENTER para pular): "
if not "!REPO_URL!"=="" (
    git remote add origin !REPO_URL!
    echo [OK] Remote 'origin' adicionado com sucesso!
)
echo.

:VERIFICAR_GITIGNORE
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
set /p MSG_COMMIT="Digite a mensagem do commit (ou ENTER para mensagem automatica): "
if "!MSG_COMMIT!"=="" (
    set "MSG_COMMIT=Atualizacao automatica em %date% %time%"
)

:: 6. Adiciona os arquivos
echo.
echo [1/3] Adicionando arquivos (git add .)...
git add .

:: 7. Faz o commit
echo [2/3] Criando commit...
git commit -m "!MSG_COMMIT!"
if %errorlevel% neq 0 (
    echo.
    echo [INFO] Nenhuma alteracao pendente para commit.
)

:: 8. Descobre branch atual
for /f "tokens=*" %%B in ('git branch --show-current') do set "CURRENT_BRANCH=%%B"
if "!CURRENT_BRANCH!"=="" set "CURRENT_BRANCH=main"

:: Verifica se existe remote configurado
git remote -v | findstr /i "origin" >nul 2>nul
if %errorlevel% neq 0 (
    echo.
    echo [AVISO] Nenhum repositorio remoto (GitHub) configurado.
    set "REPO_URL="
    set /p REPO_URL="Cole a URL do seu repositorio no GitHub para enviar agora: "
    if not "!REPO_URL!"=="" (
        git remote add origin !REPO_URL!
    ) else (
        echo [OK] Commit feito localmente. Para enviar depois ao GitHub, configure o remote.
        echo.
        pause
        exit /b
    )
)

echo [3/3] Enviando para o GitHub (git push -u origin !CURRENT_BRANCH!)...
git push -u origin !CURRENT_BRANCH!

if %errorlevel% equ 0 (
    echo.
    echo ======================================================
    echo     [SUCESSO] Repositorio sincronizado com sucesso!
    echo ======================================================
) else (
    echo.
    echo ======================================================
    echo     [ATENCAO] Houve um problema ao fazer o push!
    echo Verifique sua conexao ou se ja existem commits no GitHub.
    echo ======================================================
)

echo.
pause
