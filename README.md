# Event Aggregator

A **web-based tool** for discovering local events with personalized recommendations.

## Features
- **Aggregate events** from multiple sources (Eventbrite, mock data).
- **Filter events** by category (Tech, Music, Sports, etc.).
- **Get personalized recommendations** based on user interests.
- **Mock data support** for offline testing.

## Technical Architecture
- **Backend:** Python + Flask (for API endpoints).
- **Frontend:** HTML/CSS/JS + Bootstrap (responsive UI).
- **Database:** SQLite (for user preferences).
- **API Integration:** Eventbrite API (or mock data).

## Usage
1. **Filter events** by category using the dropdown.
2. **Get recommendations** by entering your interests (e.g., "tech, music").
3. **Click "View Event"** to open the event page in a new tab.

## Limitations
- **Mock Data:** Uses mock data if Eventbrite API key is not available.
- **No Persistence:** User preferences are not saved (extendable with SQLite).

## Future Extensions
- **User Authentication:** Save preferences and event RSVPs.
- **Calendar Integration:** Add events to Google Calendar.
- **Social Sharing:** Share events on social media.
- **Real-Time Notifications:** Notify users of new events matching their interests.

## License
MIT