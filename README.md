# Poker Quizlet

A modern poker learning application with interactive flashcards and quizzes, built with Next.js frontend and FastAPI backend.

## 🚀 Features

- **Interactive Flashcards**: Learn poker concepts with flipable flashcards
- **Quiz System**: Test your knowledge with multiple-choice questions
- **Progress Tracking**: Monitor your learning progress and achievements
- **Modern UI**: Beautiful, responsive design with Tailwind CSS
- **Real-time Updates**: Fast API responses with FastAPI backend

## 📁 Project Structure

```
Poker/
├── app/                    # Next.js frontend
│   ├── src/
│   │   ├── app/           # App router pages
│   │   │   ├── flashcards/
│   │   │   ├── quiz/
│   │   │   └── profile/
│   │   └── components/    # React components
│   ├── package.json
│   └── next.config.js
├── backend/               # FastAPI backend
│   ├── poker_quizlet/     # Python backend code
│   ├── package.json
│   └── pyproject.toml     # Poetry configuration
├── package.json           # Root workspace config
└── README.md
```

## 🛠️ Setup

### Prerequisites

- Node.js >= 18.0.0
- Python >= 3.12
- pnpm >= 8.0.0
- Poetry >= 1.7.0

### Installation

1. **Install pnpm** (if not already installed):
   ```bash
   npm install -g pnpm
   ```

2. **Install Poetry** (if not already installed):
   ```bash
   # Linux/macOS
   curl -sSL https://install.python-poetry.org | python3 -
   
   # Windows
   powershell -Command "iwr https://install.python-poetry.org -useb | iex"
   ```

3. **Install all dependencies**:
   ```bash
   pnpm install
   ```

4. **Install Python dependencies**:
   ```bash
   cd backend
   poetry install
   ```

## 🚀 Development

### Start both frontend and backend:
```bash
pnpm dev
```

This will start:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000

### Individual commands:

**Frontend only:**
```bash
pnpm --filter app dev
```

**Backend only:**
```bash
pnpm --filter backend dev
```

## 🏗️ Build

Build both frontend and backend:
```bash
pnpm build
```

## 📦 Available Scripts

- `pnpm install` - Install all dependencies
- `pnpm dev` - Start development servers for both frontend and backend
- `pnpm build` - Build both frontend and backend
- `pnpm start` - Start production servers
- `pnpm lint` - Run linting on frontend
- `pnpm test` - Run tests for both frontend and backend

### Backend-specific commands:
- `pnpm --filter backend add <package>` - Add a new Python dependency
- `pnpm --filter backend add-dev <package>` - Add a new development dependency
- `pnpm --filter backend update` - Update Python dependencies
- `pnpm --filter backend lock` - Update poetry.lock file

## 🎯 Usage

1. **Home Page**: Navigate to http://localhost:3000 to see the main dashboard
2. **Flashcards**: Click on "Flashcards" to study poker concepts
3. **Quiz**: Click on "Quiz" to test your knowledge
4. **Profile**: View your progress and achievements

## 🔧 Configuration

### Frontend Configuration
- Edit `app/next.config.js` for Next.js settings
- Edit `app/tailwind.config.js` for styling customization

### Backend Configuration
- Edit `backend/pyproject.toml` for Poetry dependencies
- Edit `backend/poker_quizlet/core/config.py` for API settings
- Database configuration in `backend/poker_quizlet/core/database.py`

## 🧪 Testing

Run tests for both frontend and backend:
```bash
pnpm test
```

## 📝 API Endpoints

The backend provides the following endpoints:
- `GET /api/flashcards` - Get all flashcards
- `GET /api/quiz` - Get quiz questions
- `POST /api/quiz/submit` - Submit quiz answers
- `GET /api/profile` - Get user profile data

## 🎨 Tech Stack

**Frontend:**
- Next.js 14 (App Router)
- React 18
- TypeScript
- Tailwind CSS
- Axios for API calls

**Backend:**
- FastAPI
- SQLAlchemy
- Alembic for migrations
- Poetry for dependency management
- Python 3.12+

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License. 