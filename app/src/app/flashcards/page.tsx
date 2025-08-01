'use client'

import { useState, useEffect } from 'react'
import Link from 'next/link'

interface Flashcard {
  id: number
  question: string
  answer: string
  category: string
}

export default function FlashcardsPage() {
  const [currentCard, setCurrentCard] = useState(0)
  const [isFlipped, setIsFlipped] = useState(false)
  const [flashcards, setFlashcards] = useState<Flashcard[]>([])

  useEffect(() => {
    // Mock data - in real app, this would come from API
    const mockFlashcards: Flashcard[] = [
      {
        id: 1,
        question: "What is a Royal Flush?",
        answer: "A Royal Flush is the highest-ranking poker hand, consisting of A, K, Q, J, 10 of the same suit.",
        category: "Hand Rankings"
      },
      {
        id: 2,
        question: "What is a Straight Flush?",
        answer: "A Straight Flush is five consecutive cards of the same suit, such as 5-6-7-8-9 of hearts.",
        category: "Hand Rankings"
      },
      {
        id: 3,
        question: "What is a Full House?",
        answer: "A Full House consists of three cards of one rank and two cards of another rank, like three 8s and two 4s.",
        category: "Hand Rankings"
      },
      {
        id: 4,
        question: "What is the 'flop' in Texas Hold'em?",
        answer: "The flop is the first three community cards dealt face up after the first betting round.",
        category: "Game Rules"
      },
      {
        id: 5,
        question: "What is a 'bluff'?",
        answer: "A bluff is betting or raising with a weak hand to make opponents think you have a strong hand.",
        category: "Strategy"
      }
    ]
    setFlashcards(mockFlashcards)
  }, [])

  const nextCard = () => {
    setIsFlipped(false)
    setCurrentCard((prev) => (prev + 1) % flashcards.length)
  }

  const previousCard = () => {
    setIsFlipped(false)
    setCurrentCard((prev) => (prev - 1 + flashcards.length) % flashcards.length)
  }

  const flipCard = () => {
    setIsFlipped(!isFlipped)
  }

  if (flashcards.length === 0) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-green-900 via-green-800 to-green-700 flex items-center justify-center">
        <div className="text-center text-white">
          <div className="text-4xl mb-4">🃏</div>
          <h1 className="text-2xl font-bold mb-4">Loading flashcards...</h1>
        </div>
      </div>
    )
  }

  const currentFlashcard = flashcards[currentCard]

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
            Card {currentCard + 1} of {flashcards.length}
          </div>
        </div>

        <div className="max-w-2xl mx-auto">
          <div className="text-center mb-8">
            <h1 className="text-4xl font-bold text-white mb-4">Flashcards</h1>
            <div className="text-green-200 text-sm bg-white/10 px-4 py-2 rounded-full inline-block">
              {currentFlashcard.category}
            </div>
          </div>

          <div className="relative">
            <div 
              className={`bg-white rounded-xl shadow-2xl p-8 min-h-[400px] flex items-center justify-center cursor-pointer transition-all duration-500 transform ${
                isFlipped ? 'rotate-y-180' : ''
              }`}
              onClick={flipCard}
            >
              <div className="text-center">
                <div className="text-6xl mb-6">🃏</div>
                <h2 className="text-2xl font-semibold text-gray-800 mb-4">
                  {isFlipped ? 'Answer' : 'Question'}
                </h2>
                <p className="text-lg text-gray-600 leading-relaxed">
                  {isFlipped ? currentFlashcard.answer : currentFlashcard.question}
                </p>
                <div className="mt-6 text-sm text-gray-500">
                  {isFlipped ? 'Click to see question' : 'Click to see answer'}
                </div>
              </div>
            </div>
          </div>

          <div className="flex justify-center gap-4 mt-8">
            <button
              onClick={previousCard}
              className="px-6 py-3 bg-green-600 hover:bg-green-700 text-white font-semibold rounded-lg transition-colors duration-200"
            >
              Previous
            </button>
            <button
              onClick={flipCard}
              className="px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg transition-colors duration-200"
            >
              {isFlipped ? 'Show Question' : 'Show Answer'}
            </button>
            <button
              onClick={nextCard}
              className="px-6 py-3 bg-green-600 hover:bg-green-700 text-white font-semibold rounded-lg transition-colors duration-200"
            >
              Next
            </button>
          </div>
        </div>
      </div>
    </div>
  )
} 