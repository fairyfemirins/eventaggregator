#!/usr/bin/env python3
"""
Event Aggregator - A web-based tool for discovering local events with personalized recommendations.
"""

import os
import requests
import sqlite3
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Eventbrite API Key (use mock data if not available)
EVENTBRITE_API_KEY = os.getenv("EVENTBRITE_API_KEY", "mock_key")
EVENTBRITE_BASE_URL = "https://www.eventbriteapi.com/v3"

# Mock data for offline testing
MOCK_EVENTS = [
    {
        "id": "1",
        "name": "Tech Meetup: AI in 2026",
        "description": "A meetup to discuss the latest trends in AI for 2026.",
        "start": "2026-06-01T18:00:00",
        "end": "2026-06-01T21:00:00",
        "url": "https://www.eventbrite.com/e/tech-meetup-ai-in-2026-tickets-123456789",
        "category": "tech"
    },
    {
        "id": "2",
        "name": "Local Music Festival",
        "description": "Annual music festival featuring local artists.",
        "start": "2026-06-15T12:00:00",
        "end": "2026-06-15T23:00:00",
        "url": "https://www.eventbrite.com/e/local-music-festival-tickets-987654321",
        "category": "music"
    },
    {
        "id": "3",
        "name": "Yoga in the Park",
        "description": "Free yoga session in the park every Saturday.",
        "start": "2026-06-05T09:00:00",
        "end": "2026-06-05T10:30:00",
        "url": "https://www.eventbrite.com/e/yoga-in-the-park-tickets-567890123",
        "category": "sports"
    }
]

# Initialize SQLite database
def init_db():
    conn = sqlite3.connect('events.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            interests TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS preferences (
            user_id INTEGER,
            category TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/events', methods=['GET'])
def get_events():
    category = request.args.get('category', None)
    
    # Use mock data if API key is not available
    if EVENTBRITE_API_KEY == "mock_key":
        if category:
            events = [event for event in MOCK_EVENTS if event["category"] == category]
        else:
            events = MOCK_EVENTS
        return jsonify(events)
    
    # Call Eventbrite API
    url = f"{EVENTBRITE_BASE_URL}/events/search/"
    params = {
        "token": EVENTBRITE_API_KEY,
        "location.address": "San Francisco",
        "categories": category if category else "101,102,103,104,105,106,107,108,109,110"
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return jsonify(response.json().get("events", []))
    else:
        return jsonify(MOCK_EVENTS)

@app.route('/recommend', methods=['POST'])
def recommend_events():
    data = request.json
    user_id = data.get('user_id', 1)
    interests = data.get('interests', ['tech', 'music'])
    
    # Fetch events matching user interests
    recommended_events = []
    for interest in interests:
        events = get_events_by_category(interest)
        recommended_events.extend(events)
    
    return jsonify(recommended_events)

def get_events_by_category(category):
    # Use mock data if API key is not available
    if EVENTBRITE_API_KEY == "mock_key":
        return [event for event in MOCK_EVENTS if event["category"] == category]
    
    # Call Eventbrite API
    url = f"{EVENTBRITE_BASE_URL}/events/search/"
    params = {
        "token": EVENTBRITE_API_KEY,
        "location.address": "San Francisco",
        "categories": category
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json().get("events", [])
    else:
        return []

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5009, debug=True)