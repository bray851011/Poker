# Poetry Setup Guide

This project uses Poetry for Python dependency management. Here's how to install and use Poetry.

## 🚀 Installing Poetry

### Windows
```powershell
powershell -Command "iwr https://install.python-poetry.org -useb | iex"
```

### macOS / Linux
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

### Alternative: Using pip
```bash
pip install poetry
```

## 🔧 Verify Installation
```bash
poetry --version
```

## 📦 Poetry Commands

### Basic Commands
- `poetry install` - Install all dependencies
- `poetry install --no-root` - Install dependencies without installing the current project
- `poetry add <package>` - Add a new dependency
- `poetry add --group dev <package>` - Add a development dependency
- `poetry remove <package>` - Remove a dependency
- `poetry update` - Update all dependencies
- `poetry lock` - Update the lock file
- `poetry run <command>` - Run a command in the virtual environment

### Project-specific Commands
```bash
# Navigate to backend directory
cd backend

# Install dependencies (recommended for this project)
poetry install --no-root

# Run the development server
poetry run uvicorn poker_quizlet.main:app --reload --host 0.0.0.0 --port 8000

# Run tests
poetry run pytest

# Add a new dependency
poetry add fastapi

# Add a development dependency
poetry add --group dev pytest
```

## 🎯 Using with pnpm

Since this project uses pnpm workspaces, you can also use these commands:

```bash
# Install backend dependencies
pnpm --filter backend install:python

# Start backend development server
pnpm --filter backend dev

# Add a new Python dependency
pnpm --filter backend add <package>

# Add a development dependency
pnpm --filter backend add-dev <package>
```

## 📁 Project Structure

```
backend/
├── pyproject.toml    # Poetry configuration
├── poetry.lock       # Locked dependencies
├── poker_quizlet/    # Your Python code
└── package.json      # pnpm workspace config
```

## 🔍 Troubleshooting

### Poetry not found
Make sure Poetry is in your PATH. You may need to restart your terminal after installation.

### Virtual environment issues
Poetry creates virtual environments automatically. If you have issues:
```bash
poetry env remove python
poetry install --no-root
```

### Permission issues (Linux/macOS)
If you get permission errors, you might need to add Poetry to your PATH:
```bash
export PATH="$HOME/.local/bin:$PATH"
```

Add this to your `~/.bashrc` or `~/.zshrc` for persistence.

### Encoding issues on Windows
If you encounter encoding errors (especially with non-ASCII characters in file paths), use:
```bash
poetry install --no-root
```

This avoids installing the current project as a package and prevents encoding issues.

### README.md not found error
If you get an error about README.md not existing, use:
```bash
poetry install --no-root
```

This project is configured with `package-mode = false` to avoid these issues. 