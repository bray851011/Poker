'use client'

import { useState } from 'react'
import Link from 'next/link'

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-green-900 via-green-800 to-green-700">
      <div className="container mx-auto px-4 py-16">
        <div className="text-center">
          <h1 className="text-6xl font-bold text-white mb-8">
            Poker Quizlet
          </h1>
          <p className="text-xl text-green-100 mb-12 max-w-2xl mx-auto">
            Master poker rules and strategies with interactive flashcards and quizzes. 
            Perfect for beginners and advanced players alike.
          </p>
          
          <div className="grid md:grid-cols-2 gap-8 max-w-4xl mx-auto">
            <Link 
              href="/flashcards"
              className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-8 hover:bg-white/20 transition-all duration-300 group"
            >
              <div className="text-4xl mb-4">🃏</div>
              <h2 className="text-2xl font-semibold text-white mb-4">Flashcards</h2>
              <p className="text-green-100">
                Learn poker concepts with interactive flashcards. Flip through cards to memorize rules, 
                hand rankings, and strategies.
              </p>
            </Link>
            
            <Link 
              href="/quiz"
              className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-8 hover:bg-white/20 transition-all duration-300 group"
            >
              <div className="text-4xl mb-4">🎯</div>
              <h2 className="text-2xl font-semibold text-white mb-4">Quiz</h2>
              <p className="text-green-100">
                Test your knowledge with interactive quizzes. Challenge yourself with questions 
                about poker rules and strategies.
              </p>
            </Link>
          </div>
          
          <div className="mt-12">
            <Link 
              href="/profile"
              className="inline-flex items-center px-6 py-3 bg-green-600 hover:bg-green-700 text-white font-semibold rounded-lg transition-colors duration-200"
            >
              View Profile
            </Link>
          </div>
        </div>
      </div>
    </main>
  )
} 