@echo off
setlocal EnableDelayedExpansion
chcp 65001 >nul
title Sincronizador Git Automático - Universal

:: ==============================================================================
:: ITEM 1: Caminhos dinamicos, pastas e subpastas com espacos/acentos
:: Usa %~dp0 entre aspas para garantir que funcione em qualquer pasta ou subpasta,
:: mesmo fora do OneDrive e em caminhos com caracteres especiais.
:: ==============================================================================
cd /d "%~dp0"

echo ======================================================
echo           SINCRONIZADOR GIT AUTOMATICO
echo ======================================================
echo Diretorio de trabalho: "%CD%"
echo.

:: ------------------------------------------------------------------------------
:: VERIFICACAO: Git instalado
:: ------------------------------------------------------------------------------
where git >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERRO CRITICO] O Git nao foi encontrado no Windows!
    echo Certifique-se de que o Git esta instalado e adicionado ao PATH do sistema.
    echo Baixe em: https://git-scm.com/
    echo.
    goto :FIM_PAUSA
)

:: ==============================================================================
:: ITEM 1 (continuação): Alerta de subpastas com .git interno por engano
:: Evita conflitos de submódulos acidentais causados por clones dentro do projeto
:: ==============================================================================
for /d /r "%CD%" %%D in (.git) do (
    if /i not "%%D"=="%CD%\.git" (
        echo [ALERTA] Subpasta com .git proprio detectada: "%%D"
        echo Isso pode impedir que arquivos dessa subpasta subam corretamente.
        echo Se foi por engano, exclua a pasta .git interna dessa subpasta.
        echo.
    )
)

:: ==============================================================================
:: ITEM 2: Pasta nova sem Git - Inicializa e define branch padrao 'main'
:: ==============================================================================
git rev-parse --is-inside-work-tree >nul 2>nul
if %errorlevel% neq 0 (
    echo [INFO] Esta pasta ainda nao possui controle de versao Git.
    echo Inicializando repositorio Git automaticamente...
    git init
    git branch -M main
    echo [OK] Repositorio Git criado com a branch principal 'main'.
    echo.
)

:: ==============================================================================
:: ITEM 2 (continuação): Pedir URL do GitHub caso 'origin' nao esteja configurado
:: Nao fecha a janela se der ENTER vazio e avisa o usuario claramente
:: ==============================================================================
:CHECAR_REMOTO
set "REMOTE_URL="
for /f "tokens=*" %%A in ('git remote get-url origin 2^>nul') do set "REMOTE_URL=%%A"

if "!REMOTE_URL!"=="" (
    echo ======================================================
    echo  [CONFIGURACAO] Repositorio remoto (GitHub) nao detectado
    echo ======================================================
    set "URL_INPUT="
    set /p URL_INPUT="Cole a URL do seu repositorio no GitHub (ou ENTER para salvar so no PC): "
    if not "!URL_INPUT!"=="" (
        git remote remove origin >nul 2>nul
        git remote add origin !URL_INPUT!
        echo [OK] Repositorio remoto conectado: !URL_INPUT!
        set "REMOTE_URL=!URL_INPUT!"
    ) else (
        echo [AVISO] Nenhuma URL informada. As alteracoes serao guardadas apenas no PC.
    )
    echo.
)

:: ------------------------------------------------------------------------------
:: Criacao de .gitignore basico e remocao de travas (locks)
:: ------------------------------------------------------------------------------
if not exist ".gitignore" (
    echo Criando arquivo .gitignore inicial...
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
    echo [OK] .gitignore criado.
)

if exist ".git\index.lock" del /f /q ".git\index.lock" >nul 2>nul

:: ==============================================================================
:: ITEM 7: Pasta vazia ou apenas com subpastas vazias
:: O Git nao rastreia diretorios vazios; avisa o usuario com instrucao clara
:: ==============================================================================
set "TOTAL_ARQUIVOS=0"
for /f %%F in ('dir /a:-d /b /s "%CD%" 2^>nul ^| find /v "\.git\" ^| find /c /v ""') do set "TOTAL_ARQUIVOS=%%F"
if "%TOTAL_ARQUIVOS%"=="0" (
    echo ======================================================
    echo [AVISO] A pasta esta totalmente vazia (sem arquivos).
    echo O Git nao registra pastas vazias. Crie ao menos um arquivo
    echo ou script na pasta antes de executar a sincronizacao.
    echo ======================================================
    echo.
    goto :FIM_PAUSA
)

:: ------------------------------------------------------------------------------
:: Identifica branch atual (padrao 'main')
:: ------------------------------------------------------------------------------
set "CURRENT_BRANCH="
for /f "tokens=*" %%B in ('git branch --show-current 2^>nul') do set "CURRENT_BRANCH=%%B"
if "!CURRENT_BRANCH!"=="" set "CURRENT_BRANCH=main"

:: ------------------------------------------------------------------------------
:: Exibicao do status dos arquivos
:: ------------------------------------------------------------------------------
echo ---------------- Status dos Arquivos ----------------
git status -s
echo -----------------------------------------------------
echo.

:: ==============================================================================
:: ITEM 3: Tratar ENTER vazio na mensagem de commit (gera data/hora automatica)
:: ==============================================================================
set "MSG_COMMIT="
set /p MSG_COMMIT="Digite a mensagem do commit (ou ENTER para mensagem automatica): "
if "!MSG_COMMIT!"=="" (
    set "MSG_COMMIT=Atualizacao automatica em %date% %time%"
)

:: ==============================================================================
:: ITEM 4: Tratar "nothing to commit" (sem alteracoes novas)
:: ==============================================================================
echo.
echo [1/3] Verificando e adicionando arquivos (git add .)...
git add .

set "TEM_MUDANCAS=0"
git status --porcelain | findstr /r "^[MADRCU]" >nul 2>nul
if %errorlevel% equ 0 set "TEM_MUDANCAS=1"

if "!TEM_MUDANCAS!"=="1" (
    echo [2/3] Criando commit: "!MSG_COMMIT!"...
    git commit -m "!MSG_COMMIT!"
) else (
    echo [2/3] [INFO] Nao ha novos arquivos ou modificacoes para commit.
)

:: Se nao ha remoto configurado, encerra avisando que salvou no PC
if "!REMOTE_URL!"=="" (
    echo.
    echo ======================================================
    echo [SUCESSO LOCAL] Repositorio salvo localmente no computador!
    echo Quando quiser conectar ao GitHub, basta abrir este script novamente.
    echo ======================================================
    goto :FIM_PAUSA
)

:: ==============================================================================
:: ITENS 5 e 6: Integracao com Remoto, Push, Pull, Divergencias e Conflitos
:: ==============================================================================
echo.
echo [3/3] Sincronizando com o GitHub (branch: !CURRENT_BRANCH!)...

:: Tenta o push inicial
git push -u origin !CURRENT_BRANCH! 2>nul
if %errorlevel% equ 0 (
    echo.
    echo ======================================================
    echo     [SUCESSO] Repositorio sincronizado com o GitHub!
    echo ======================================================
    goto :FIM_PAUSA
)

:: Se o push falhou, pode ser que o remoto tenha commits novos (ex: README criado no GitHub)
echo.
echo [AVISO] O envio direto falhou. Sincronizando alteracoes do GitHub primeiro...

:: Tentativa de pull comum
git pull origin !CURRENT_BRANCH! >nul 2>nul
if %errorlevel% neq 0 (
    :: Tenta pull com historicos nao relacionados (repositorio recem-criado no GitHub com README/License)
    echo Integrando historico remoto com '--allow-unrelated-histories'...
    git pull origin !CURRENT_BRANCH! --allow-unrelated-histories --no-edit >nul 2>nul
)

:: Checa se ocorreu conflito de merge
git status | findstr /i "conflict" >nul 2>nul
if %errorlevel% equ 0 (
    echo.
    echo ======================================================
    echo [CONFLITO DETECTADO]
    echo Existem arquivos modificados tanto no seu PC quanto no GitHub!
    echo Abra os arquivos em conflito, resolva as marcas e rode o script novamente.
    echo ======================================================
    goto :FIM_PAUSA
)

:: Tenta o push novamente apos o pull
git push -u origin !CURRENT_BRANCH!
if %errorlevel% equ 0 (
    echo.
    echo ======================================================
    echo     [SUCESSO] Repositorio sincronizado com o GitHub!
    echo ======================================================
) else (
    echo.
    echo ======================================================
    echo [FALHA NO ENVIO]
    echo Nao foi possivel enviar os arquivos ao GitHub.
    echo Motivos comuns:
    echo  1. Sem conexao com a internet ou erro de DNS.
    echo  2. Sem permissao de escrita no repositorio ou login pendente.
    echo  3. URL incorreta do repositorio.
    echo ======================================================
)

:: ==============================================================================
:: ITEM 3 (continuação): Pausa garantida no final de qualquer fluxo
:: ==============================================================================
:FIM_PAUSA
echo.
echo Pressione qualquer tecla para fechar esta janela...
pause >nul
exit /b
