from ai.triage_model import triage_classifier

class HealthChatbot:
    def __init__(self):
        self.faq_responses = {
            "nearest hospital": "You can find nearby health facilities in the 'Resources' section of our app.",
            "book appointment": "To book an appointment, go to the 'Consultation' section and select a convenient time with a doctor.",
            "phc": "PHC stands for Primary Health Center, a community-based health clinic providing basic medical services."
        }
        self.generic_response = "I'm a health assistant. If you're feeling unwell, please describe your symptoms like 'fever above 39 for 2 days' for a quick check."

    def query(self, user_text):
        user_text = user_text.strip().lower()
        
        # Check for symptoms first using triage logic
        symptoms = ["fever", "vomiting", "headache", "stomach pain", "diarrhea", "cough"]
        if any(s in user_text for s in symptoms):
            result = triage_classifier.analyze(user_text)
            # Format response with visual indicators
            indicator = "🔴" if result.get('severity') == 'CRITICAL' else "🟡" if result.get('severity') == 'MODERATE' else "🟢"
            response = f"{indicator} **{result['severity']} ALERT**\n\n{result['recommendation']}\n\n*Note: This is an AI guide, not a medical diagnosis.*"
            return response

        # Exact/Partial FAQ match
        for key, response in self.faq_responses.items():
            if key in user_text:
                return response
        
        # Common greeting logic
        if any(greet in user_text for greet in ['hi', 'hello', 'hey']):
            return "Hello! How can I help you today? You can ask me about common symptoms, finding a hospital, or booking an appointment."
            
        return self.generic_response

chatbot_bot = HealthChatbot()
