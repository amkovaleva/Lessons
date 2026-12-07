@echo off
setlocal
set "T=%TEMP%\lessons-check"
if exist "%T%" rmdir /s /q "%T%"
mkdir "%T%"
copy /y mkdocs.yml "%T%\" >nul
copy /y requirements.txt "%T%\" >nul
copy /y styles.css "%T%\" >nul
xcopy docs "%T%\docs" /E /I /Q >nul
xcopy python_docs "%T%\python_docs" /E /I /Q >nul
xcopy haskell_docs "%T%\haskell_docs" /E /I /Q >nul
xcopy scripts\merge_site.py "%T%\scripts\" /I /Q >nul
for %%f in (variant*.html) do copy /y "%%f" "%T%\" >nul
for %%f in (*.pdf) do copy /y "%%f" "%T%\" >nul
cd /d "%T%"
python scripts\merge_site.py
if errorlevel 1 exit /b 1
python -m mkdocs build
exit /b %errorlevel%
