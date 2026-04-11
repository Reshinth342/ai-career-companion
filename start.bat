@echo off
echo =============================================
echo   InternHub AI — Starting Server
echo =============================================

cd /d "%~dp0backend"

echo.
echo [1/3] Installing Python dependencies...
pip install -r requirements.txt --quiet

echo.
echo [2/3] Starting FastAPI server on http://localhost:8000
echo    - API docs: http://localhost:8000/docs
echo    - Frontend: Open frontend\index.html in your browser
echo    - Admin:    admin@internhub.com / admin123
echo.

echo [3/3] Server starting (press Ctrl+C to stop)...
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
