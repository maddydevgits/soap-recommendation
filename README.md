# Skin Care Soap Recommendation System

A Flask web application that fetches pH and skin moisture values from ThingSpeak IoT cloud and uses OpenAI to provide personalized soap recommendations.

## Features

- 📊 Real-time data fetching from ThingSpeak IoT cloud
- 🤖 AI-powered soap recommendations using OpenAI
- 🎨 Modern UI with Tailwind CSS
- 📱 Responsive design

## Prerequisites

- Python 3.8 or higher
- ThingSpeak account with a channel configured
- OpenAI API key

## Setup Instructions

### 1. Clone or navigate to the project directory

```bash
cd /Users/ms/Desktop/revanth-team-project
```

### 2. Create a virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:

```
THINGSPEAK_CHANNEL_ID=your_channel_id_here
THINGSPEAK_READ_API_KEY=your_read_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

### 5. ThingSpeak Configuration

1. Go to [ThingSpeak](https://thingspeak.com/) and create an account
2. Create a new channel
3. Configure your channel:
   - **Field 1**: pH Level
   - **Field 2**: Skin Moisture
4. Note your Channel ID and Read API Key
5. Update your `.env` file with these values

### 6. OpenAI Configuration

1. Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. Add it to your `.env` file

## Running the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## API Endpoints

### GET `/api/data`
Fetches the latest pH and skin moisture values from ThingSpeak.

**Response:**
```json
{
  "success": true,
  "pH": 6.5,
  "skin_moisture": 45.2,
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### GET/POST `/api/recommendation`
Gets soap recommendation based on skin metrics.

**POST Body (optional):**
```json
{
  "pH": 6.5,
  "skin_moisture": 45.2
}
```

**Response:**
```json
{
  "success": true,
  "pH": 6.5,
  "skin_moisture": 45.2,
  "recommendation": "Based on your skin metrics..."
}
```

## Project Structure

```
revanth-team-project/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
├── .gitignore           # Git ignore file
├── README.md            # This file
└── templates/
    └── index.html       # Main HTML template
```

## Notes

- The application assumes **Field 1** is pH and **Field 2** is skin moisture in your ThingSpeak channel. Adjust these in `app.py` if your channel uses different field numbers.
- Make sure your ThingSpeak channel is set to public or you have the correct API key for private channels.
- The OpenAI API uses GPT-3.5-turbo model. You can change this in `app.py` if needed.

## Troubleshooting

- **"OpenAI API key not configured"**: Make sure your `.env` file has the correct `OPENAI_API_KEY`
- **"Failed to fetch data from ThingSpeak"**: Verify your Channel ID and Read API Key are correct
- **Connection errors**: Ensure your internet connection is active and ThingSpeak/OpenAI services are accessible

## License

This project is open source and available for personal and educational use.

