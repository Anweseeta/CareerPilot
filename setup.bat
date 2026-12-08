@echo off
cd /d "%~dp0"
python -m venv .venv || goto fail
.venv\Scripts\python.exe -m pip install -r requirements.txt || goto fail
if not exist .env copy .env.example .env
 echo Setup complete. Run run.bat.
pause
exit /b 0
:fail
echo Setup failed. Check Python 3.11 or 3.12 and internet access.
pause
exit /b 1
