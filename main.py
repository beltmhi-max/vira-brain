from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # This allows your GitHub website to talk to this Python brain

@app.route('/generate', methods=['POST'])
def generate_script():
    data = request.json
    video_url = data.get('url')
    
    # 2026 AI Logic: This is where we call Cerebras/OpenAI
    # For now, let's make it return a real "Viral Template"
    viral_script = f"""
    🚀 VIRAL SCRIPT FOR: {video_url}
    
    HOOK: "Stop scrolling! If you saw this video, you're missing the 1% secret."
    BODY: "Most people just watch, but the real value is in the data. This video proves that..."
    CTA: "Comment 'GOLD' if you want the full breakdown!"
    """
    
    return jsonify({"script": viral_script})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=10000)