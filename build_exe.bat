@echo off
REM === Génère MangaReader.exe (à lancer sous Windows) ===
REM Utilise Python 3.12 si disponible (le plus compatible avec Kivy), sinon le Python par défaut.
set PY=python
py -3.12 --version >nul 2>&1 && set PY=py -3.12
%PY% --version
if exist venv rmdir /s /q venv
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
%PY% -m venv venv
call venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt pyinstaller
if errorlevel 1 goto erreur
pyinstaller --noconfirm MangaReader.spec
if errorlevel 1 goto erreur
if not exist dist\MangaReader.exe goto erreur
echo.
echo Termine : dist\MangaReader.exe
pause
exit /b 0

:erreur
echo.
echo ERREUR pendant la creation de l'exe (voir les messages ci-dessus).
pause
exit /b 1
