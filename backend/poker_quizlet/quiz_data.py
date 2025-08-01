"""
Poker quiz data including questions, categories, and flashcards
"""

import json
from poker_quizlet.models import QuizCategory, QuizQuestion, Flashcard


# Quiz Categories
QUIZ_CATEGORIES = [
    {
        "name": "Hand Rankings",
        "description": "Learn the hierarchy of poker hands from high card to royal flush",
        "difficulty": "easy"
    },
    {
        "name": "Poker Rules",
        "description": "Basic poker rules and gameplay mechanics",
        "difficulty": "easy"
    },
    {
        "name": "Strategy",
        "description": "Advanced poker strategy and decision making",
        "difficulty": "hard"
    },
    {
        "name": "Terminology",
        "description": "Poker terms and jargon",
        "difficulty": "medium"
    }
]

# Quiz Questions
QUIZ_QUESTIONS = {
    "Hand Rankings": [
        {
            "question_text": "What is the highest ranking poker hand?",
            "correct_answer": "Royal Flush",
            "options": ["Royal Flush", "Straight Flush", "Four of a Kind", "Full House"],
            "explanation": "A Royal Flush is the highest possible hand in poker, consisting of A, K, Q, J, 10 of the same suit.",
            "difficulty": "easy"
        },
        {
            "question_text": "Which hand beats a straight?",
            "correct_answer": "Flush",
            "options": ["Three of a Kind", "Two Pair", "Flush", "High Card"],
            "explanation": "A flush (five cards of the same suit) beats a straight (five consecutive cards of any suit).",
            "difficulty": "medium"
        },
        {
            "question_text": "What is the lowest ranking hand in poker?",
            "correct_answer": "High Card",
            "options": ["One Pair", "High Card", "Two Pair", "Three of a Kind"],
            "explanation": "High Card is the lowest ranking hand when no other hand combinations are made.",
            "difficulty": "easy"
        },
        {
            "question_text": "Which hand consists of three cards of one rank and two cards of another rank?",
            "correct_answer": "Full House",
            "options": ["Full House", "Four of a Kind", "Flush", "Straight"],
            "explanation": "A Full House consists of three cards of one rank and two cards of another rank.",
            "difficulty": "medium"
        },
        {
            "question_text": "What beats a flush?",
            "correct_answer": "Full House",
            "options": ["Straight", "Full House", "Three of a Kind", "Two Pair"],
            "explanation": "A Full House beats a Flush in poker hand rankings.",
            "difficulty": "medium"
        }
    ],
    "Poker Rules": [
        {
            "question_text": "How many cards are dealt to each player in Texas Hold'em?",
            "correct_answer": "2",
            "options": ["1", "2", "3", "4"],
            "explanation": "In Texas Hold'em, each player receives 2 hole cards.",
            "difficulty": "easy"
        },
        {
            "question_text": "How many community cards are dealt in Texas Hold'em?",
            "correct_answer": "5",
            "options": ["3", "4", "5", "6"],
            "explanation": "Five community cards are dealt: 3 on the flop, 1 on the turn, and 1 on the river.",
            "difficulty": "easy"
        },
        {
            "question_text": "What is the first betting round in Texas Hold'em called?",
            "correct_answer": "Pre-flop",
            "options": ["Pre-flop", "Flop", "Turn", "River"],
            "explanation": "Pre-flop is the first betting round after players receive their hole cards.",
            "difficulty": "easy"
        },
        {
            "question_text": "What is a 'check' in poker?",
            "correct_answer": "Passing the action to the next player without betting",
            "options": ["Folding your hand", "Raising the bet", "Passing the action to the next player without betting", "Calling the current bet"],
            "explanation": "Checking means passing the action to the next player without making a bet.",
            "difficulty": "medium"
        },
        {
            "question_text": "What happens when all players check on the river?",
            "correct_answer": "The hand goes to showdown",
            "options": ["The hand is a tie", "The hand goes to showdown", "The pot is split", "The dealer wins"],
            "explanation": "When all players check on the river, the hand goes to showdown where the best hand wins.",
            "difficulty": "medium"
        }
    ],
    "Strategy": [
        {
            "question_text": "What is 'position' in poker?",
            "correct_answer": "Your seat relative to the dealer button",
            "options": ["Your chip stack size", "Your seat relative to the dealer button", "The strength of your hand", "The number of players at the table"],
            "explanation": "Position refers to your seat relative to the dealer button, which affects betting order.",
            "difficulty": "medium"
        },
        {
            "question_text": "What is a 'bluff' in poker?",
            "correct_answer": "Betting with a weak hand to make opponents fold",
            "options": ["Always betting the maximum", "Betting with a weak hand to make opponents fold", "Folding strong hands", "Checking with strong hands"],
            "explanation": "Bluffing is betting with a weak hand to make opponents fold stronger hands.",
            "difficulty": "medium"
        },
        {
            "question_text": "What is 'pot odds'?",
            "correct_answer": "The ratio of the current bet to the pot size",
            "options": ["The total number of chips in play", "The ratio of the current bet to the pot size", "The number of players in the hand", "The time limit for betting"],
            "explanation": "Pot odds are the ratio of the current bet to the pot size, used to determine if a call is profitable.",
            "difficulty": "hard"
        },
        {
            "question_text": "What is 'implied odds'?",
            "correct_answer": "Potential future winnings if you hit your draw",
            "options": ["The current pot size", "Potential future winnings if you hit your draw", "The cost of calling", "The number of outs you have"],
            "explanation": "Implied odds consider potential future winnings if you hit your draw, not just the current pot.",
            "difficulty": "hard"
        },
        {
            "question_text": "What is 'fold equity'?",
            "correct_answer": "The probability that your opponent will fold",
            "options": ["The value of your hand", "The probability that your opponent will fold", "The size of the pot", "The number of cards in the deck"],
            "explanation": "Fold equity is the probability that your opponent will fold to your bet or raise.",
            "difficulty": "hard"
        }
    ],
    "Terminology": [
        {
            "question_text": "What is a 'fish' in poker?",
            "correct_answer": "A weak or inexperienced player",
            "options": ["A strong player", "A weak or inexperienced player", "The dealer", "A type of hand"],
            "explanation": "A 'fish' is a weak or inexperienced player who is easy to win money from.",
            "difficulty": "medium"
        },
        {
            "question_text": "What is a 'shark' in poker?",
            "correct_answer": "A skilled and experienced player",
            "options": ["A type of hand", "A skilled and experienced player", "The dealer", "A beginner"],
            "explanation": "A 'shark' is a skilled and experienced player who preys on weaker players.",
            "difficulty": "medium"
        },
        {
            "question_text": "What is a 'donk bet'?",
            "correct_answer": "A bet made out of position after calling pre-flop",
            "options": ["A very large bet", "A bet made out of position after calling pre-flop", "A small bet", "A bet made with a strong hand"],
            "explanation": "A donk bet is a bet made out of position after calling pre-flop, often considered poor play.",
            "difficulty": "hard"
        },
        {
            "question_text": "What is 'the nuts'?",
            "correct_answer": "The best possible hand given the community cards",
            "options": ["A pair of aces", "The best possible hand given the community cards", "A royal flush", "Any strong hand"],
            "explanation": "The nuts refers to the best possible hand given the current community cards.",
            "difficulty": "medium"
        },
        {
            "question_text": "What is a 'bad beat'?",
            "correct_answer": "Losing with a strong hand to a weaker hand",
            "options": ["Winning with a weak hand", "Losing with a strong hand to a weaker hand", "Folding a strong hand", "Making a bad call"],
            "explanation": "A bad beat is when you lose with a strong hand to a weaker hand that got lucky.",
            "difficulty": "medium"
        }
    ]
}

# Flashcards
FLASHCARDS = [
    # Hand Rankings
    {"front": "Royal Flush", "back": "A, K, Q, J, 10 of the same suit - the highest possible hand", "category": "Hand Rankings", "difficulty": "easy"},
    {"front": "Straight Flush", "back": "Five consecutive cards of the same suit", "category": "Hand Rankings", "difficulty": "easy"},
    {"front": "Four of a Kind", "back": "Four cards of the same rank", "category": "Hand Rankings", "difficulty": "easy"},
    {"front": "Full House", "back": "Three cards of one rank and two cards of another rank", "category": "Hand Rankings", "difficulty": "medium"},
    {"front": "Flush", "back": "Five cards of the same suit", "category": "Hand Rankings", "difficulty": "medium"},
    {"front": "Straight", "back": "Five consecutive cards of any suit", "category": "Hand Rankings", "difficulty": "medium"},
    {"front": "Three of a Kind", "back": "Three cards of the same rank", "category": "Hand Rankings", "difficulty": "easy"},
    {"front": "Two Pair", "back": "Two cards of one rank and two cards of another rank", "category": "Hand Rankings", "difficulty": "easy"},
    {"front": "One Pair", "back": "Two cards of the same rank", "category": "Hand Rankings", "difficulty": "easy"},
    {"front": "High Card", "back": "No matching cards - highest card wins", "category": "Hand Rankings", "difficulty": "easy"},
    
    # Poker Rules
    {"front": "Hole Cards", "back": "The two private cards dealt to each player in Texas Hold'em", "category": "Poker Rules", "difficulty": "easy"},
    {"front": "Community Cards", "back": "The five cards dealt face-up in the center of the table", "category": "Poker Rules", "difficulty": "easy"},
    {"front": "Flop", "back": "The first three community cards dealt simultaneously", "category": "Poker Rules", "difficulty": "easy"},
    {"front": "Turn", "back": "The fourth community card dealt", "category": "Poker Rules", "difficulty": "easy"},
    {"front": "River", "back": "The fifth and final community card dealt", "category": "Poker Rules", "difficulty": "easy"},
    {"front": "Blind", "back": "Forced bets made by the two players to the left of the dealer", "category": "Poker Rules", "difficulty": "medium"},
    {"front": "Ante", "back": "A forced bet made by all players before the hand begins", "category": "Poker Rules", "difficulty": "medium"},
    {"front": "Call", "back": "To match the current bet amount", "category": "Poker Rules", "difficulty": "easy"},
    {"front": "Raise", "back": "To increase the current bet amount", "category": "Poker Rules", "difficulty": "easy"},
    {"front": "Fold", "back": "To discard your hand and exit the current hand", "category": "Poker Rules", "difficulty": "easy"},
    
    # Strategy
    {"front": "Position", "back": "Your seat relative to the dealer button - later position is advantageous", "category": "Strategy", "difficulty": "medium"},
    {"front": "Pot Odds", "back": "The ratio of the current bet to the pot size", "category": "Strategy", "difficulty": "hard"},
    {"front": "Implied Odds", "back": "Potential future winnings if you hit your draw", "category": "Strategy", "difficulty": "hard"},
    {"front": "Fold Equity", "back": "The probability that your opponent will fold to your bet", "category": "Strategy", "difficulty": "hard"},
    {"front": "Bluff", "back": "Betting with a weak hand to make opponents fold", "category": "Strategy", "difficulty": "medium"},
    {"front": "Semi-Bluff", "back": "Betting with a drawing hand that could improve", "category": "Strategy", "difficulty": "hard"},
    {"front": "Value Bet", "back": "Betting with a strong hand to extract maximum value", "category": "Strategy", "difficulty": "medium"},
    {"front": "Slow Play", "back": "Checking or calling with a strong hand to trap opponents", "category": "Strategy", "difficulty": "medium"},
    {"front": "Outs", "back": "Cards that will improve your hand to the best hand", "category": "Strategy", "difficulty": "medium"},
    {"front": "Drawing Dead", "back": "Having no outs to improve your hand", "category": "Strategy", "difficulty": "hard"},
    
    # Terminology
    {"front": "Fish", "back": "A weak or inexperienced player", "category": "Terminology", "difficulty": "medium"},
    {"front": "Shark", "back": "A skilled and experienced player", "category": "Terminology", "difficulty": "medium"},
    {"front": "Donk Bet", "back": "A bet made out of position after calling pre-flop", "category": "Terminology", "difficulty": "hard"},
    {"front": "The Nuts", "back": "The best possible hand given the community cards", "category": "Terminology", "difficulty": "medium"},
    {"front": "Bad Beat", "back": "Losing with a strong hand to a weaker hand", "category": "Terminology", "difficulty": "medium"},
    {"front": "Cooler", "back": "A situation where you have a strong hand but lose to an even stronger hand", "category": "Terminology", "difficulty": "hard"},
    {"front": "Tilt", "back": "Playing emotionally after a bad beat or loss", "category": "Terminology", "difficulty": "medium"},
    {"front": "Muck", "back": "To discard your hand without showing it", "category": "Terminology", "difficulty": "medium"},
    {"front": "All-in", "back": "Betting all of your remaining chips", "category": "Terminology", "difficulty": "easy"},
    {"front": "Bubble", "back": "The last position before the money in a tournament", "category": "Terminology", "difficulty": "hard"}
]


def populate_database(db_session):
    """Populate the database with quiz data"""
    
    # Create categories
    categories = {}
    for category_data in QUIZ_CATEGORIES:
        category = QuizCategory(**category_data)
        db_session.add(category)
        db_session.commit()
        db_session.refresh(category)
        categories[category.name] = category
    
    # Create questions
    for category_name, questions_data in QUIZ_QUESTIONS.items():
        category = categories[category_name]
        for question_data in questions_data:
            question = QuizQuestion(
                category_id=category.id,
                question_text=question_data["question_text"],
                correct_answer=question_data["correct_answer"],
                options=json.dumps(question_data["options"]),
                explanation=question_data["explanation"],
                difficulty=question_data["difficulty"]
            )
            db_session.add(question)
    
    # Create flashcards
    for flashcard_data in FLASHCARDS:
        flashcard = Flashcard(**flashcard_data)
        db_session.add(flashcard)
    
    db_session.commit() 