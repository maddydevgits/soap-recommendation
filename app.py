from flask import Flask, render_template, jsonify, request
import requests
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

app = Flask(__name__)

# Configuration - Set these in your .env file
THINGSPEAK_CHANNEL_ID = os.getenv('THINGSPEAK_CHANNEL_ID', '')
THINGSPEAK_READ_API_KEY = os.getenv('THINGSPEAK_READ_API_KEY', '')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')

# Initialize OpenAI client
if OPENAI_API_KEY:
    openai_client = OpenAI(api_key=OPENAI_API_KEY)


def get_thingspeak_data():
    """Fetch pH and skin moisture values from ThingSpeak"""
    try:
        url = f"https://api.thingspeak.com/channels/{THINGSPEAK_CHANNEL_ID}/feeds/last.json"
        params = {
            'api_key': THINGSPEAK_READ_API_KEY
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # Assuming field1 is pH and field2 is skin moisture
        # Adjust field names based on your ThingSpeak channel configuration
        pH_value = data.get('field1', None)
        skin_moisture = data.get('field2', None)
        
        return {
            'success': True,
            'pH': float(pH_value) if pH_value else None,
            'skin_moisture': float(skin_moisture) if skin_moisture else None,
            'timestamp': data.get('created_at', '')
        }
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'pH': None,
            'skin_moisture': None
        }


def get_soap_recommendation(pH_value, skin_moisture):
    """Get soap recommendation from OpenAI based on pH and skin moisture values"""
    if not OPENAI_API_KEY:
        return {
            'success': False,
            'error': 'OpenAI API key not configured'
        }
    
    try:
        prompt = f"""Based on the following skin health metrics, recommend appropriate soaps:

- pH Level: {pH_value if pH_value else 'Not available'}
- Skin Moisture Level: {skin_moisture if skin_moisture else 'Not available'}

Please provide:
1. Recommended soap types (e.g., gentle, moisturizing, pH-balanced, etc.)
2. Specific ingredients to look for
3. Ingredients to avoid
4. General skincare advice based on these readings

Keep the response concise and practical."""

        response = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a skincare expert providing personalized soap recommendations based on skin pH and moisture levels."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.7
        )
        
        recommendation = response.choices[0].message.content
        
        return {
            'success': True,
            'recommendation': recommendation
        }
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }


@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')


@app.route('/api/data', methods=['GET'])
def get_data():
    """API endpoint to get ThingSpeak data"""
    data = get_thingspeak_data()
    return jsonify(data)


@app.route('/api/recommendation', methods=['GET', 'POST'])
def get_recommendation():
    """API endpoint to get soap recommendation"""
    if request.method == 'POST':
        # Get data from request body
        pH_value = request.json.get('pH')
        skin_moisture = request.json.get('skin_moisture')
    else:
        # Fetch from ThingSpeak
        thingspeak_data = get_thingspeak_data()
        if not thingspeak_data['success']:
            return jsonify(thingspeak_data)
        
        pH_value = thingspeak_data['pH']
        skin_moisture = thingspeak_data['skin_moisture']
    
    if pH_value is None and skin_moisture is None:
        return jsonify({
            'success': False,
            'error': 'No data available from ThingSpeak'
        })
    
    recommendation = get_soap_recommendation(pH_value, skin_moisture)
    
    # Combine data
    result = {
        'pH': pH_value,
        'skin_moisture': skin_moisture,
        **recommendation
    }
    
    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=4000)

