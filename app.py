# app.py
from flask import Flask, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enables CORS for all routes

daily_tips = [
    [
        {"icon": "🥗", "text": "Eat a serving of green vegetables with every meal."},
        {"icon": "🚶‍♂️", "text": "Take a 30-minute walk outdoors today."},
        {"icon": "🧊", "text": "Drink at least 8 glasses of water to stay hydrated."}
    ],
    [
        {"icon": "⏰", "text": "Sleep for at least 7 hours to boost immunity."},
        {"icon": "🍎", "text": "Include a fresh fruit for breakfast."},
        {"icon": "🧘", "text": "Practice deep breathing or meditation for 5 minutes."}
    ],
    [
        {"icon": "🧼", "text": "Wash your hands before and after meals."},
        {"icon": "🥤", "text": "Avoid sugary drinks, choose water instead."},
        {"icon": "💊", "text": "Take your vitamins after doctor consultation."}
    ],
    [
        {"icon": "🌞", "text": "Get some sunlight for Vitamin D."},
        {"icon": "🚫", "text": "Avoid junk food and fried snacks."},
        {"icon": "😄", "text": "Smile and connect with a friend today."}
    ],
    [
        {"icon": "🍚", "text": "Eat your meals at regular times."},
        {"icon": "🛁", "text": "Take a refreshing bath to relax."},
        {"icon": "📵", "text": "Limit screen time before bed."}
    ],
    [
        {"icon": "🥦", "text": "Add fiber-rich foods like broccoli to your lunch."},
        {"icon": "🐟", "text": "If possible, include lean protein like fish or lentils."},
        {"icon": "🪥", "text": "Brush your teeth twice a day."}
    ],
    [
        {"icon": "🗓️", "text": "Plan your meals for the week ahead."},
        {"icon": "🚲", "text": "Try cycling or any fun exercise."},
        {"icon": "📖", "text": "Read a book to calm your mind."}
    ]
]

@app.route('/api/health-tips', methods=['GET'])
def get_health_tips():
    today = datetime.now()
    day_index = today.weekday()  # Monday=0, Sunday=6
    # Adjust for Sunday=0 in your array
    index = (day_index + 1) % 7
    tips = daily_tips[index]
    date_str = today.strftime('%A, %B %d, %Y')
    return jsonify({
        'date': date_str,
        'tips': tips
    })

if __name__ == '__main__':
    app.run(debug=True)
