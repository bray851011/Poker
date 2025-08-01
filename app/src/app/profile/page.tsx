'use client'

import { useState, useEffect } from 'react'
import Link from 'next/link'

interface UserStats {
  totalQuizzes: number
  averageScore: number
  totalFlashcards: number
  streakDays: number
  bestScore: number
}

export default function ProfilePage() {
  const [userStats, setUserStats] = useState<UserStats>({
    totalQuizzes: 0,
    averageScore: 0,
    totalFlashcards: 0,
    streakDays: 0,
    bestScore: 0
  })

  useEffect(() => {
    // Mock data - in real app, this would come from API
    setUserStats({
      totalQuizzes: 12,
      averageScore: 85,
      totalFlashcards: 45,
      streakDays: 7,
      bestScore: 100
    })
  }, [])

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
        </div>

        <div className="max-w-4xl mx-auto">
          <div className="text-center mb-12">
            <div className="w-24 h-24 bg-white/20 rounded-full flex items-center justify-center mx-auto mb-6">
              <span className="text-4xl">👤</span>
            </div>
            <h1 className="text-4xl font-bold text-white mb-4">Your Profile</h1>
            <p className="text-green-200 text-lg">
              Track your progress and achievements in poker learning
            </p>
          </div>

          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mb-12">
            <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6">
              <div className="text-3xl mb-4">📊</div>
              <h3 className="text-xl font-semibold text-white mb-2">Total Quizzes</h3>
              <div className="text-3xl font-bold text-green-400">{userStats.totalQuizzes}</div>
              <p className="text-green-200 text-sm mt-2">Quizzes completed</p>
            </div>

            <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6">
              <div className="text-3xl mb-4">🎯</div>
              <h3 className="text-xl font-semibold text-white mb-2">Average Score</h3>
              <div className="text-3xl font-bold text-green-400">{userStats.averageScore}%</div>
              <p className="text-green-200 text-sm mt-2">Your performance</p>
            </div>

            <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6">
              <div className="text-3xl mb-4">🃏</div>
              <h3 className="text-xl font-semibold text-white mb-2">Flashcards Studied</h3>
              <div className="text-3xl font-bold text-green-400">{userStats.totalFlashcards}</div>
              <p className="text-green-200 text-sm mt-2">Cards reviewed</p>
            </div>

            <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6">
              <div className="text-3xl mb-4">🔥</div>
              <h3 className="text-xl font-semibold text-white mb-2">Streak Days</h3>
              <div className="text-3xl font-bold text-green-400">{userStats.streakDays}</div>
              <p className="text-green-200 text-sm mt-2">Days in a row</p>
            </div>

            <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6">
              <div className="text-3xl mb-4">🏆</div>
              <h3 className="text-xl font-semibold text-white mb-2">Best Score</h3>
              <div className="text-3xl font-bold text-green-400">{userStats.bestScore}%</div>
              <p className="text-green-200 text-sm mt-2">Highest achieved</p>
            </div>

            <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6">
              <div className="text-3xl mb-4">📈</div>
              <h3 className="text-xl font-semibold text-white mb-2">Progress</h3>
              <div className="text-3xl font-bold text-green-400">85%</div>
              <p className="text-green-200 text-sm mt-2">Overall completion</p>
            </div>
          </div>

          <div className="grid md:grid-cols-2 gap-8">
            <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-8">
              <h2 className="text-2xl font-semibold text-white mb-6">Recent Activity</h2>
              <div className="space-y-4">
                <div className="flex items-center justify-between p-4 bg-white/5 rounded-lg">
                  <div className="flex items-center">
                    <span className="text-2xl mr-3">🎯</span>
                    <div>
                      <div className="text-white font-medium">Completed Quiz</div>
                      <div className="text-green-200 text-sm">Score: 90%</div>
                    </div>
                  </div>
                  <div className="text-green-200 text-sm">2 hours ago</div>
                </div>
                <div className="flex items-center justify-between p-4 bg-white/5 rounded-lg">
                  <div className="flex items-center">
                    <span className="text-2xl mr-3">🃏</span>
                    <div>
                      <div className="text-white font-medium">Studied Flashcards</div>
                      <div className="text-green-200 text-sm">15 cards reviewed</div>
                    </div>
                  </div>
                  <div className="text-green-200 text-sm">1 day ago</div>
                </div>
                <div className="flex items-center justify-between p-4 bg-white/5 rounded-lg">
                  <div className="flex items-center">
                    <span className="text-2xl mr-3">🏆</span>
                    <div>
                      <div className="text-white font-medium">Achievement Unlocked</div>
                      <div className="text-green-200 text-sm">Perfect Score!</div>
                    </div>
                  </div>
                  <div className="text-green-200 text-sm">3 days ago</div>
                </div>
              </div>
            </div>

            <div className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-8">
              <h2 className="text-2xl font-semibold text-white mb-6">Quick Actions</h2>
              <div className="space-y-4">
                <Link
                  href="/quiz"
                  className="flex items-center p-4 bg-green-600 hover:bg-green-700 rounded-lg transition-colors duration-200"
                >
                  <span className="text-2xl mr-3">🎯</span>
                  <div>
                    <div className="text-white font-medium">Take a Quiz</div>
                    <div className="text-green-200 text-sm">Test your knowledge</div>
                  </div>
                </Link>
                <Link
                  href="/flashcards"
                  className="flex items-center p-4 bg-blue-600 hover:bg-blue-700 rounded-lg transition-colors duration-200"
                >
                  <span className="text-2xl mr-3">🃏</span>
                  <div>
                    <div className="text-white font-medium">Study Flashcards</div>
                    <div className="text-green-200 text-sm">Review concepts</div>
                  </div>
                </Link>
                <div className="flex items-center p-4 bg-purple-600 hover:bg-purple-700 rounded-lg transition-colors duration-200 cursor-pointer">
                  <span className="text-2xl mr-3">📊</span>
                  <div>
                    <div className="text-white font-medium">View Analytics</div>
                    <div className="text-green-200 text-sm">Detailed progress</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
} 