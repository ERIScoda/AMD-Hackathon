import os
import json
import base64
from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, template_folder='templates')
CORS(app)

print(f"Template folder: {app.template_folder}")
print(f"Absolute path to templates: {os.path.abspath(app.template_folder)}")

# Configure Gemini API
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

def get_gemini_response(prompt, model_name="gemini-1.5-flash"):
    """Helper to get text response from Gemini."""
    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"Error calling Gemini: {e}")
        return None

def get_gemini_vision_response(prompt, image_data, model_name="gemini-1.5-flash"):
    """Helper to get response from Gemini with an image."""
    try:
        model = genai.GenerativeModel(model_name)
        # Base64 to bytes
        img_bytes = base64.b64decode(image_data)
        response = model.generate_content([prompt, {'mime_type': 'image/jpeg', 'data': img_bytes}])
        return response.text
    except Exception as e:
        print(f"Error calling Gemini Vision: {e}")
        return None

@app.route('/')
def index():
    """Serve the frontend index page."""
    return send_from_directory('templates', 'index.html')

@app.route('/api/recommend', methods=['POST'])
def recommend():
    """
    Suggest 3 alternative or complementary Nykaa products.
    Input: {product_code, liked: bool, skin_tone, associate_notes}
    """
    data = request.json
    product_code = data.get('product_code', 'Unknown Product')
    liked = data.get('liked', True)
    skin_tone = data.get('skin_tone', 'unknown skin tone')
    associate_notes = data.get('associate_notes', '')

    sentiment = "liked" if liked else "didn't like"
    
    prompt = (
        f"A customer with {skin_tone} tried {product_code}. They {sentiment} it. "
        f"Context from store associate: {associate_notes}. "
        f"Suggest 3 alternative or complementary Nykaa products with shade names. "
        f"Be specific and concise. Format as a JSON list of objects with 'name', 'shade', and 'reason' keys."
    )

    recommendation_text = get_gemini_response(prompt)
    
    if recommendation_text:
        # Try to parse JSON from response, fallback to raw text if needed
        try:
            # Clean up potential markdown formatting
            cleaned_text = recommendation_text.strip()
            if cleaned_text.startswith("```json"):
                cleaned_text = cleaned_text[7:-3].strip()
            elif cleaned_text.startswith("```"):
                cleaned_text = cleaned_text[3:-3].strip()
            
            recommendations = json.loads(cleaned_text)
            return jsonify({"recommendations": recommendations})
        except:
            return jsonify({"recommendations": [{"name": "Recommendation", "shade": "N/A", "reason": recommendation_text}]})
    
    return jsonify({"error": "Failed to get recommendations"}), 500

@app.route('/api/skin-tone', methods=['POST'])
def predict_skin_tone():
    """
    Predict skin tone (warm/cool/neutral) from an image.
    Input: {image_base64}
    """
    data = request.json
    image_base64 = data.get('image_base64')
    
    if not image_base64:
        return jsonify({"error": "No image data provided"}), 400

    # Remove data URL prefix if present
    if "," in image_base64:
        image_base64 = image_base64.split(",")[1]

    prompt = "Analyze this photo of skin and predict the undertone: warm, cool, or neutral. Return only one word."
    
    prediction = get_gemini_vision_response(prompt, image_base64)
    
    if prediction:
        tone = prediction.strip().lower()
        if any(t in tone for t in ["warm", "cool", "neutral"]):
            # Filter for just the keyword
            for t in ["warm", "cool", "neutral"]:
                if t in tone:
                    return jsonify({"skin_tone": t})
        return jsonify({"skin_tone": tone})

    return jsonify({"error": "Failed to analyze skin tone"}), 500

@app.route('/health', methods=['GET'])
def health():
    """Basic health check."""
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8081))
    app.run(host='0.0.0.0', port=port)
