@echo off
setlocal
cd /d "%~dp0latex"

echo [1/2] Compiling LaTeX document (Pass 1)...
pdflatex -interaction=nonstopmode -file-line-error main.tex > compile_pass1.log 2>&1

if /i not "%1"=="fast" (
    echo [2/2] Running Pass 2 for TOC, cross-references, and tables...
    pdflatex -interaction=nonstopmode -file-line-error main.tex > compile_pass2.log 2>&1
)

findstr /C:"! LaTeX Error" /C:"! Emergency stop" /C:"Fatal error" main.log > nul
if not errorlevel 1 (
    echo [WARNING] LaTeX errors detected. Check latex\main.log for details.
)

if exist main.pdf (
    echo [OK] Compilation complete!
    copy /y main.pdf "..\GovtITPrepNote.pdf" > nul
    if errorlevel 1 (
        echo [ERROR] Could not update GovtITPrepNote.pdf. Close any PDF viewer holding it open and re-run compile.bat!
        exit /b 1
    ) else (
        echo [OK] Updated GovtITPrepNote.pdf
    )
) else (
    echo [ERROR] Compilation failed. Check latex\main.log for details.
    exit /b 1
)

endlocal
