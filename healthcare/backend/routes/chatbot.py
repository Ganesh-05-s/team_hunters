from flask import Blueprint, jsonify, request
from ai.chatbot_engine import chatbot_bot

chatbot_bp = Blueprint('chatbot', __name__)

@chatbot_bp.route('/query', methods=['POST'])
def chatbot_query():
    """Provides automated healthcare FAQ and basic assistance for users"""
    data = request.get_json()
    # Accept both 'message' (new) and 'query' (legacy) keys
    user_text = data.get('message', data.get('query', ''))
    
    if not user_text:
        return jsonify({"response": "I didn't catch that. Could you please repeat?"}), 400

    # Matching logic: identify user intent and return matching response
    response_text = chatbot_bot.query(user_text)
    
    return jsonify({
        "response": response_text
    })

@chatbot_bp.route('/faqs', methods=['GET'])
def get_chatbot_faqs():
    """Returns a list of predefined FAQs for quick-reply buttons"""
    return jsonify({
        "faqs": [
            "I have fever", "Nearest hospital", "Book appointment", "Symptoms of flu", "What is a PHC?"
        ]
    })
