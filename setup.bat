@echo off
echo 🚀 Setting up Poker Quizlet Project...

REM Check if pnpm is installed
pnpm --version >nul 2>&1
if errorlevel 1 (
    echo ❌ pnpm is not installed. Please install it first:
    echo npm install -g pnpm
    pause
    exit /b 1
)

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install it first.
    pause
    exit /b 1
)

REM Check if Poetry is installed
poetry --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Poetry is not installed. Please install it first:
    echo powershell -Command "iwr https://install.python-poetry.org -useb | iex"
    pause
    exit /b 1
)

echo 📦 Installing dependencies...

REM Install frontend dependencies
echo Installing frontend dependencies...
cd app
pnpm install
cd ..

REM Install backend dependencies
echo Installing backend dependencies...
cd backend
poetry install --no-root
cd ..

REM Install root dependencies
echo Installing root dependencies...
pnpm install

echo ✅ Setup complete!
echo.
echo 🎯 To start development:
echo   pnpm dev
echo.
echo 🏗️ To build the project:
echo   pnpm build
echo.
echo 📖 For more information, see README.md
pause 