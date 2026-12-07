@echo off
setlocal
cd /d "%~dp0"
set "LLAMA_DIR=X:\llama.cpp"
set "MODEL=%LLAMA_DIR%\models\qwen2.5-coder-7b-instruct-q4_k_m-00001-of-00002.gguf"
py -3.12 --version >nul 2>&1 || goto missing
where npm.cmd >nul 2>&1 || goto missing
if not exist "frontend\node_modules" goto missing
powershell -NoProfile -Command "try { if ((Invoke-RestMethod http://127.0.0.1:8080/health -TimeoutSec 3).status -eq 'ok') {exit 0} } catch {}; exit 1"
if not errorlevel 1 goto web
if not exist "%LLAMA_DIR%\llama-server.exe" goto missing
if not exist "%MODEL%" goto missing
powershell -NoProfile -Command "if (Get-Process llama-server -ErrorAction SilentlyContinue) {exit 1}"
if errorlevel 1 goto busy
start "Qwen local" /D "%LLAMA_DIR%" "%LLAMA_DIR%\llama-server.exe" -m "%MODEL%" -ngl 99 -c 4096 -b 128 -ub 64 -np 1 -t 4 --host 127.0.0.1 --port 8080
:web
powershell -NoProfile -Command "if (Get-NetTCPConnection -State Listen -LocalPort 8000,5173 -ErrorAction SilentlyContinue) {exit 1}"
if errorlevel 1 goto busy
start "SQL Mentor Backend" /D "%~dp0" cmd /k py -3.12 backend/start_ai_demo.py
start "SQL Mentor Frontend" /D "%~dp0frontend" cmd /k npm.cmd run dev
 echo Open http://127.0.0.1:5173 after servers are ready.
 echo Fictional demo only. Close server windows with Ctrl+C.
pause
exit /b 0
:missing
echo Missing Python 3.12, Node dependencies or local Qwen files. See README_v30.md.
pause
exit /b 1
:busy
echo A server is already running or loading. Check existing terminals; do not start duplicates.
pause
exit /b 1
