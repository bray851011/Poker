#!/bin/bash

echo "🚀 Setting up Poker Quizlet Project..."

# Check if pnpm is installed
if ! command -v pnpm &> /dev/null; then
    echo "❌ pnpm is not installed. Please install it first:"
    echo "npm install -g pnpm"
    exit 1
fi

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install it first."
    exit 1
fi

# Check if Poetry is installed
if ! command -v poetry &> /dev/null; then
    echo "❌ Poetry is not installed. Please install it first:"
    echo "curl -sSL https://install.python-poetry.org | python3 -"
    exit 1
fi

echo "📦 Installing dependencies..."

# Install frontend dependencies
echo "Installing frontend dependencies..."
cd app
pnpm install
cd ..

# Install backend dependencies
echo "Installing backend dependencies..."
cd backend
poetry install --no-root
cd ..

# Install root dependencies
echo "Installing root dependencies..."
pnpm install

echo "✅ Setup complete!"
echo ""
echo "🎯 To start development:"
echo "  pnpm dev"
echo ""
echo "🏗️ To build the project:"
echo "  pnpm build"
echo ""
echo "📖 For more information, see README.md" 