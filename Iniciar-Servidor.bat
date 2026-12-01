@echo off
setlocal
cd /d "%~dp0"
title WMK Future Instrument Factory - Servidor de Testes
if not exist "server.py" (
    echo ERRO: coloque este BAT na mesma pasta do server.py.
    pause
    exit /b 1
)
set "PY=python"
python -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>&1
if errorlevel 1 (
    set "PY=py -3"
    py -3 -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>&1
    if errorlevel 1 (
        echo ERRO: instale Python 3.10 ou superior.
        pause
        exit /b 1
    )
)
echo Servidor: http://127.0.0.1:8765
echo Para encerrar, pressione Ctrl+C.
echo.
if not exist ".env" copy ".env.example" ".env" >nul
echo Configure a chave Groq no arquivo .env; reinicie apos editar.
start "" powershell.exe -NoProfile -WindowStyle Hidden -Command "for ($i=0; $i -lt 30; $i++) { try { $r=Invoke-WebRequest -UseBasicParsing -Uri 'http://127.0.0.1:8765/' -TimeoutSec 1; if ($r.StatusCode -eq 200) { Start-Process 'http://127.0.0.1:8765/'; break } } catch {} ; Start-Sleep -Milliseconds 500 }"
%PY% -u server.py
if errorlevel 1 echo O servidor foi encerrado com erro. Confira as mensagens acima.
pause
endlocal
