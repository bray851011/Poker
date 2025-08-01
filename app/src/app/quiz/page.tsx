'use client'

import { useState, useEffect } from 'react'
import Link from 'next/link'

interface QuizQuestion {
  id: number
  question: string
  options: string[]
  correctAnswer: number
  explanation: string
}

export default function QuizPage() {
  const [currentQuestion, setCurrentQuestion] = useState(0)
  const [selectedAnswer, setSelectedAnswer] = useState<number | null>(null)
  const [showResult, setShowResult] = useState(false)
  const [score, setScore] = useState(0)
  const [quizQuestions, setQuizQuestions] = useState<QuizQuestion[]>([])

  useEffect(() => {
    // Mock data - in real app, this would come from API
    const mockQuestions: QuizQuestion[] = [
      {
        id: 1,
        question: "Which poker hand is the highest ranking?",
        options: ["Royal Flush", "Straight Flush", "Four of a Kind", "Full House"],
        correctAnswer: 0,
        explanation: "A Royal Flush (A, K, Q, J, 10 of the same suit) is the highest-ranking poker hand."
      },
      {
        id: 2,
        question: "What is the 'turn' in Texas Hold'em?",
        options: ["The first betting round", "The fourth community card", "The final betting round", "The dealer's card"],
        correctAnswer: 1,
        explanation: "The turn is the fourth community card dealt face up after the flop."
      },
      {
        id: 3,
        question: "What does 'check' mean in poker?",
        options: ["To fold your hand", "To bet all your chips", "To pass the action to the next player", "To raise the bet"],
        correctAnswer: 2,
        explanation: "To check means to pass the action to the next player without making a bet."
      },
      {
        id: 4,
        question: "What is a 'pot' in poker?",
        options: ["The dealer's position", "The total amount of chips in play", "The community cards", "A type of bet"],
        correctAnswer: 1,
        explanation: "The pot is the total amount of chips or money that players are competing for."
      },
      {
        id: 5,
        question: "What is a 'bluff'?",
        options: ["A type of hand", "Betting with a weak hand to deceive opponents", "A rule violation", "A betting strategy"],
        correctAnswer: 1,
        explanation: "A bluff is betting or raising with a weak hand to make opponents think you have a strong hand."
      }
    ]
    setQuizQuestions(mockQuestions)
  }, [])

  const handleAnswerSelect = (answerIndex: number) => {
    if (showResult) return
    setSelectedAnswer(answerIndex)
  }

  const handleSubmit = () => {
    if (selectedAnswer === null) return
    
    if (selectedAnswer === quizQuestions[currentQuestion].correctAnswer) {
      setScore(score + 1)
    }
    setShowResult(true)
  }

  const handleNext = () => {
    setSelectedAnswer(null)
    setShowResult(false)
    setCurrentQuestion(currentQuestion + 1)
  }

  const handleRestart = () => {
    setCurrentQuestion(0)
    setSelectedAnswer(null)
    setShowResult(false)
    setScore(0)
  }

  if (quizQuestions.length === 0) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-green-900 via-green-800 to-green-700 flex items-center justify-center">
        <div className="text-center text-white">
          <div className="text-4xl mb-4">🎯</div>
          <h1 className="text-2xl font-bold mb-4">Loading quiz...</h1>
        </div>
      </div>
    )
  }

  const currentQuestionData = quizQuestions[currentQuestion]
  const isLastQuestion = currentQuestion === quizQuestions.length - 1

  if (currentQuestion >= quizQuestions.length) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-green-900 via-green-800 to-green-700">
        <div className="container mx-auto px-4 py-16">
          <div className="max-w-2xl mx-auto text-center">
            <div className="text-6xl mb-8">🎉</div>
            <h1 className="text-4xl font-bold text-white mb-8">Quiz Complete!</h1>
            <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-8 mb-8">
              <h2 className="text-2xl font-semibold text-white mb-4">Your Score</h2>
              <div className="text-6xl font-bold text-green-400 mb-4">
                {score}/{quizQuestions.length}
              </div>
              <div className="text-green-200">
                {score === quizQuestions.length ? "Perfect! 🏆" : 
                 score >= quizQuestions.length * 0.8 ? "Great job! 🎯" :
                 score >= quizQuestions.length * 0.6 ? "Good effort! 👍" : "Keep practicing! 📚"}
              </div>
            </div>
            <div className="flex gap-4 justify-center">
              <button
                onClick={handleRestart}
                className="px-6 py-3 bg-green-600 hover:bg-green-700 text-white font-semibold rounded-lg transition-colors duration-200"
              >
                Restart Quiz
              </button>
              <Link
                href="/"
                className="px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg transition-colors duration-200"
              >
                Back to Home
              </Link>
            </div>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-900 via-green-800 to-green-700">
      <div className="container mx-auto px-4 py-8">
        <div className="flex justify-between items-center mb-8">
          <Link 
            href="/"
            className="text-white hover:text-green-200 transition-colors duration-200"
          >
            ← Back to Home
          </Link>
          <div className="text-white">
            Question {currentQuestion + 1} of {quizQuestions.length}
          </div>
        </div>

        <div className="max-w-2xl mx-auto">
          <div className="text-center mb-8">
            <h1 className="text-4xl font-bold text-white mb-4">Poker Quiz</h1>
            <div className="text-green-200">
              Score: {score}/{currentQuestion + (showResult ? 1 : 0)}
            </div>
          </div>

          <div className="bg-white rounded-xl shadow-2xl p-8 mb-8">
            <h2 className="text-2xl font-semibold text-gray-800 mb-6">
              {currentQuestionData.question}
            </h2>

            <div className="space-y-4">
              {currentQuestionData.options.map((option, index) => (
                <button
                  key={index}
                  onClick={() => handleAnswerSelect(index)}
                  disabled={showResult}
                  className={`w-full text-left p-4 rounded-lg border-2 transition-all duration-200 ${
                    selectedAnswer === index
                      ? showResult
                        ? index === currentQuestionData.correctAnswer
                          ? 'border-green-500 bg-green-50'
                          : 'border-red-500 bg-red-50'
                        : 'border-blue-500 bg-blue-50'
                      : showResult && index === currentQuestionData.correctAnswer
                      ? 'border-green-500 bg-green-50'
                      : 'border-gray-200 hover:border-gray-300'
                  }`}
                >
                  <span className="font-medium text-gray-800">{option}</span>
                </button>
              ))}
            </div>

            {showResult && (
              <div className="mt-6 p-4 bg-blue-50 border border-blue-200 rounded-lg">
                <h3 className="font-semibold text-blue-800 mb-2">
                  {selectedAnswer === currentQuestionData.correctAnswer ? '✅ Correct!' : '❌ Incorrect'}
                </h3>
                <p className="text-blue-700">{currentQuestionData.explanation}</p>
              </div>
            )}
          </div>

          <div className="flex justify-center gap-4">
            {!showResult ? (
              <button
                onClick={handleSubmit}
                disabled={selectedAnswer === null}
                className="px-8 py-3 bg-green-600 hover:bg-green-700 disabled:bg-gray-400 text-white font-semibold rounded-lg transition-colors duration-200"
              >
                Submit Answer
              </button>
            ) : (
              <button
                onClick={handleNext}
                className="px-8 py-3 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg transition-colors duration-200"
              >
                {isLastQuestion ? 'Finish Quiz' : 'Next Question'}
              </button>
            )}
          </div>
        </div>
      </div>
    </div>
  )
} 