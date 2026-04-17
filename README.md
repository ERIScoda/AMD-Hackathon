# NykaaBridge 💄

NykaaBridge is a phygital retail companion for Nykaa, bridging the gap between digital wishlists and in-store experiences. It helps customers plan their store visits, try products efficiently, and get AI-powered recommendations based on their skin tone and personal preferences.

## Features

### 🛍️ Customer Flow
- **Wishlist Builder**: Categorize products as "Want to Buy" or "Want to Try In-Store".
- **Store Visit Planner**: Get an optimized try-on checklist for your store visit.
- **In-Store Discovery**: Scan/Enter product codes and get instant Gemini AI recommendations based on your liked/disliked items and predicted skin tone.
- **Shade Diary**: Log your testing results with photos and notes for future reference.

### 👩‍💼 Store Associate Flow
- **Customer Lookup**: View customer wishlists and predicted skin tones to provide personalized assistance.
- **Associate Notes**: Add expert observations that inform future AI recommendations.

## Tech Stack
- **Backend**: Python Flask
- **Frontend**: Vanilla HTML/CSS/JS (SPA Feel)
- **Database**: Firebase Realtime Database
- **AI**: Gemini Pro (Text) & Gemini Pro Vision (Image Analysis)
- **Deployment**: Dockerized for Google Cloud Run

## Setup Instructions

### Prerequisites
- Python 3.11+
- Firebase Project (Realtime Database enabled)
- Google Cloud Project with Gemini API and Maps JavaScript API enabled

### Local Development

1. **Clone the repository**
2. **Set up environment variables**:
   Create a `.env` file from `.env.example`:
   ```bash
   cp .env.example .env
   ```
   Fill in your `GEMINI_API_KEY` and `FIREBASE_CONFIG`.
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the app**:
   ```bash
   python app.py
   ```
   The app will be available at `http://localhost:8080`.

### Running Tests
```bash
pytest test_app.py
```

### Docker Deployment
```bash
docker build -t nykaabridge .
docker run -p 8080:8080 -e GEMINI_API_KEY=... -e FIREBASE_CONFIG=... nykaabridge
```

## Google Services Used
    - Gemini Pro for personalized product recommendations.
    - Gemini Pro Vision for predicting skin undertones.
    - Google Cloud Run for scalable deployment.
