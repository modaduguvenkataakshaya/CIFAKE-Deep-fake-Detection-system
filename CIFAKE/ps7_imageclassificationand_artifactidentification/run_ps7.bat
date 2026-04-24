@echo off
setlocal

cd /d "%~dp0"

echo ===============================================
echo PS7 Project Launcher
echo Root: %CD%
echo ===============================================
echo.
echo Choose an option:
echo   1. Install all dependencies
echo   2. Run backend in Flask API mode (port 5000)
echo   3. Run backend in Gradio mode (port 7860)
echo   4. Run frontend only (Vite)
echo   5. Run frontend + backend (Flask mode)
echo   6. Exit
echo.

set /p CHOICE=Enter choice (1-6): 

if "%CHOICE%"=="1" goto :install
if "%CHOICE%"=="2" goto :backend_flask
if "%CHOICE%"=="3" goto :backend_gradio
if "%CHOICE%"=="4" goto :frontend
if "%CHOICE%"=="5" goto :both
if "%CHOICE%"=="6" goto :end

echo Invalid choice.
goto :end

:install
echo.
echo Installing backend dependencies...
if exist ".venv\Scripts\activate.bat" (
  call ".venv\Scripts\activate.bat"
)
cd /d "%~dp0PS7_Backend"
pip install -r requirements.txt
if errorlevel 1 goto :error

echo.
echo Installing frontend dependencies...
cd /d "%~dp0PS7_Frontend"
npm install
if errorlevel 1 goto :error

echo.
echo Dependency installation complete.
goto :end

:backend_flask
echo.
echo Starting backend in Flask API mode...
if exist ".venv\Scripts\activate.bat" (
  call ".venv\Scripts\activate.bat"
)
cd /d "%~dp0PS7_Backend"
set USE_FLASK=1
set PORT=5000
python app.py
goto :end

:backend_gradio
echo.
echo Starting backend in Gradio mode...
if exist ".venv\Scripts\activate.bat" (
  call ".venv\Scripts\activate.bat"
)
cd /d "%~dp0PS7_Backend"
set USE_FLASK=0
set PORT=7860
python app.py
goto :end

:frontend
echo.
echo Starting frontend...
cd /d "%~dp0PS7_Frontend"
npm run dev
goto :end

:both
echo.
echo Starting backend and frontend in separate windows...
start "PS7 Backend (Flask)" cmd /k "cd /d %~dp0PS7_Backend && if exist %~dp0.venv\Scripts\activate.bat call %~dp0.venv\Scripts\activate.bat && set USE_FLASK=1 && set PORT=5000 && python app.py"
start "PS7 Frontend" cmd /k "cd /d %~dp0PS7_Frontend && npm run dev"
echo.
echo Backend API: http://127.0.0.1:5000
echo Frontend:    http://127.0.0.1:5173
goto :end

:error
echo.
echo Command failed. Please check the error output above.

:end
echo.
echo Done.
endlocal
