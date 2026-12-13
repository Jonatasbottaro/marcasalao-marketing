@echo off
rem Inicializador cotidiano do Video Studio (HF-FIRST-05G).
rem Resolve a raiz a partir deste arquivo; nao depende de caminho fixo nem de IDE.
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
  py -3 "%~dp0tools\launcher_studio.py" "%~dp0"
) else (
  where python >nul 2>nul
  if not errorlevel 1 (
    python "%~dp0tools\launcher_studio.py" "%~dp0"
  ) else (
    echo [ERRO] Python nao encontrado no PATH. Instale Python 3.11+ ou abra o projeto pela IDE.
    pause
    exit /b 1
  )
)
if errorlevel 1 pause
endlocal
