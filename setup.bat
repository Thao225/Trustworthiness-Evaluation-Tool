@echo off

:: ===== backend =====
echo.
cd %~dp0
if not exist .venv (
    python -m venv .venv
)

echo
call .venv\Scripts\activate.bat

echo
pip install --upgrade pip
pip install -r requirements.txt

:: ===== webbapp =====
echo.
cd webapp

if not exist package.json (
    npm init -y
)

echo
npm install react react-dom axios
install react-icons recharts
npm install

echo
npm run build

:: ===== Khởi động Flask =====
echo.
cd ..
call .venv\Scripts\activate.bat
set FLASK_APP=backend/server.py
set FLASK_ENV=production
flask run

pause

