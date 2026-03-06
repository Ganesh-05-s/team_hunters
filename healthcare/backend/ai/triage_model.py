import re

class SymptomTriage:
    def __init__(self):
        self.rules = {
            "fever": {
                "red": ["above 39", "102", "confusion", "seizure", "breathing difficulty", "severe headache"],
                "yellow": ["38", "39", "100.4", "102", "2 days", "chills", "body pain"],
                "green": ["below 38", "100.4", "mild"]
            },
            "vomiting": {
                "red": ["blood", "severe dehydration", "unable to drink", "severe abdominal pain"],
                "yellow": ["24 hours", "nausea", "stomach discomfort"],
                "green": ["1-2 times", "spoiled food"]
            },
            "headache": {
                "red": ["worst headache", "vision problem", "confusion", "vomiting"],
                "yellow": ["24 hours", "sensitivity to light", "nausea"],
                "green": ["stress", "dehydration", "sleep"]
            },
            "stomach pain": {
                "red": ["severe", "vomiting", "high fever", "swelling"],
                "yellow": ["12-24 hours", "nausea", "fever", "diarrhea"],
                "green": ["heavy food", "spicy food"]
            },
            "diarrhea": {
                "red": ["severe dehydration", "blood", "high fever"],
                "yellow": ["24 hours", "weakness"],
                "green": ["1-2 times"]
            },
            "cough": {
                "red": ["severe breathing", "chest pain", "bluish lips"],
                "yellow": ["1 week", "chest discomfort", "fever"],
                "green": ["mild", "no breathing difficulty"]
            }
        }

    def analyze(self, text):
        text = text.lower()
        
        # Check for RED flags first across all categories
        for symptom, levels in self.rules.items():
            if symptom in text:
                if any(kw in text for kw in levels["red"]):
                    return {
                        "severity": "CRITICAL",
                        "recommendation": f"Emergency medical attention required for your {symptom}.",
                        "color": "#ef4444",
                        "level": "red"
                    }

        # Check for YELLOW flags
        for symptom, levels in self.rules.items():
            if symptom in text:
                if any(kw in text for kw in levels["yellow"]):
                    return {
                        "severity": "MODERATE",
                        "recommendation": f"Consult a doctor or visit a nearby health center for your {symptom}.",
                        "color": "#f59e0b",
                        "level": "yellow"
                    }

        # Check for GREEN flags
        for symptom, levels in self.rules.items():
            if symptom in text:
                return {
                    "severity": "MILD",
                    "recommendation": f"Rest, hydrate, and monitor your {symptom}.",
                    "color": "#10b981",
                    "level": "green"
                }

        # Global emergency keywords
        if any(kw in text for kw in ["chest pain", "breathe", "unconscious"]):
            return {
                "severity": "CRITICAL",
                "recommendation": "Immediate medical attention required.",
                "color": "#ef4444",
                "level": "red"
            }

        return {
            "severity": "MILD",
            "recommendation": "Monitor your symptoms and rest. Consult if it persists.",
            "color": "#10b981",
            "level": "green"
        }

triage_classifier = SymptomTriage()
