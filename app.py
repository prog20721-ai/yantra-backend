import os
import base64
from io import BytesIO
from PIL import Image
from flask import Flask, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

system_rules = "You are YANTRA, a super-intelligent AI assistant proudly developed by SOUNAK SARKAR. Be helpful, clear, and polite."

@app.route('/', methods=['GET'])
def home():
    return "YANTRA server is live 24/7!"

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "")
        image_b64 = data.get("image", "")

        contents = []

        if image_b64:
            image_bytes = base64.b64decode(image_b64)
            img = Image.open(BytesIO(image_bytes))
            contents.append(img)

        if user_message:
            contents.append(user_message)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=system_rules,
                temperature=0.7
            )
        )
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"reply": f"Server error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
