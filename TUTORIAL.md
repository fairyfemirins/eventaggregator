# Event Aggregator - Reproducible Setup Guide

## Prerequisites
- Python 3.8+
- pip
- A modern web browser (Chrome, Firefox, Edge)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/fairyfemirins/eventaggregator.git
cd eventaggregator
```

### 2. Create a Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies
```bash
pip install flask requests python-dotenv
```

### 4. (Optional) Set Up Eventbrite API Key
1. Sign up for a free API key at [Eventbrite API](https://www.eventbrite.com/platform/api).
2. Create a `.env` file in the project directory:
   ```bash
   echo "EVENTBRITE_API_KEY=your_api_key_here" > .env
   ```

### 5. Run the Server
```bash
python3 app.py
```

### 6. Access the App
Open your browser and navigate to:
```
http://localhost:5009
```

## Usage

### 1. Filter Events
- Select a **category** (Tech, Music, Sports, etc.).
- Click **"Apply Filters"** to view events in that category.

### 2. Get Recommendations
- Enter your **interests** (e.g., "tech, music").
- Click **"Get Recommendations"** to view personalized events.

### 3. View Event Details
- Click **"View Event"** to open the event page in a new tab.

## Troubleshooting

### 1. Port Already in Use
If port `5009` is already in use, change the port in `app.py`:
```python
app.run(host='0.0.0.0', port=5010, debug=True)
```

### 2. Eventbrite API Not Working
- Ensure your API key is correct in `.env`.
- Check the **rate limits** (500 requests/day for free tier).
- Use **mock data** for offline testing.

### 3. Frontend Not Loading
- Ensure the server is running (`python3 app.py`).
- Check the browser console for errors.

## License
MIT