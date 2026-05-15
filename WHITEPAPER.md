# Event Aggregator - Design Decisions & Rationale

## Problem Statement
Users want to **discover local events** but are overwhelmed by scattered sources (Eventbrite, Meetup, Facebook, etc.). This project provides a **centralized, personalized event discovery tool** that aggregates events and recommends them based on user interests.

## Design Decisions

### 1. Backend: Flask
- **Why Flask?** Lightweight, easy to set up, and ideal for small-scale web apps.
- **Why Eventbrite API?** Provides **structured event data** with categories, dates, and ticketing.
- **Why Mock Data?** Ensures the app works **offline or without an API key**.

### 2. Frontend: HTML/CSS/JS + Bootstrap
- **Why Bootstrap?** Ensures a **responsive, mobile-friendly UI** with minimal effort.
- **Why Vanilla JS?** Simplifies deployment and avoids heavy frameworks like React.

### 3. Event Filtering Logic
- **Category Filtering:** Users can filter events by **Tech, Music, Sports, etc.**
- **Personalized Recommendations:** Users can input interests (e.g., "tech, music") to get tailored event suggestions.

### 4. Database: SQLite
- **Why SQLite?** Lightweight, file-based, and ideal for small-scale persistence.
- **User Preferences:** Stores user interests for future recommendations.

## Challenges & Solutions

### 1. API Rate Limits
- **Challenge:** Eventbrite API has **rate limits** (500 requests/day for free tier).
- **Solution:** Cache responses and use **mock data** for testing.

### 2. Offline Support
- **Challenge:** Users may not have an API key.
- **Solution:** **Mock data** ensures the app works offline.

### 3. Scalability
- **Challenge:** In-memory storage does not scale for large numbers of users.
- **Solution:** Future work includes **user authentication** and **persistent storage**.

## Future Work
- **User Authentication:** Add login via Google/GitHub to save preferences.
- **Calendar Integration:** Add events to Google Calendar.
- **Social Sharing:** Share events on social media.
- **Real-Time Notifications:** Notify users of new events matching their interests.

## License
MIT