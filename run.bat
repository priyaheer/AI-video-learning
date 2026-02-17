@echo off
REM Smart Video Learning Tool - Windows Run Script

echo ==================================
echo Smart Video Learning Tool
echo ==================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo WARNING: Virtual environment not found. Creating one...
    python -m venv venv
    echo Virtual environment created
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate

REM Check if dependencies are installed
if not exist "venv\Scripts\flask.exe" (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo Dependencies installed
    echo.
)

REM Check if .env file exists
if not exist ".env" (
    echo WARNING: .env file not found!
    echo Creating .env from .env.example...
    copy .env.example .env
    echo.
    echo IMPORTANT: Please edit .env file and add your OpenAI API key!
    echo Get your API key from: https://platform.openai.com/api-keys
    echo.
    pause
)

REM Start the application
echo.
echo Starting application...
echo ==================================
echo.
python app.py
