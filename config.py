# "object" = Python dict {}  -> ALWAYS needs "properties": {...} and "required": [...]
# "array"  = Python list []  -> ALWAYS needs "items": {...}


MODEL = "gemini-3.5-flash-lite"
LANGUAGES = ["English", "Hindi", "Hinglish"]
LEVELS = ["Beginner", "Intermediate", "Advanced"]

NOTES_SCHEMA = {
    "type": "object",
    "properties":{
        "title": {"type": "string"},
        "summary": {"type": "string"},
        "chapters":{
            "type": "array",
            "items":{
                "type": "object",
                "properties":{
                    "start": {"type": "string"},
                    "heading": {"type": "string"},
                    "key_points": {
                        "type": "array",
                        "items":{"type": "string"} 
                    }
                },
                "required": ["start", "heading", "key_points"]
            }
        },
        "key_terms":{
            "type": "array",
            "items":{
                "type": "object",
                "properties":{
                    "term": {"type": "string"},
                    "definition": {"type": "string"}
                },
                "required": ["term", "definition"]
            }
        }
    },
    "required": ["title", "summary", "chapters", "key_terms"]
}

NOTES_PROMPT = """
• Use both what is said and what is shown (slides, code, whiteboard)
• Split the video into chapters in time order, with the real start time as MM:SS or HH:MM:SS
• Write 3-6 short key points per chapter
• List key terms with a one-line definition
• Write for a {level} audience in {language}
• Include only what is in the video
"""

FLASHCARD_SCHEMA = {
    "type": "object",
    "properties":{
        "cards": {
            "type": "array",
            "items":{
                "type": "object",
                "properties": {
                    "front": {"type": "string"},
                    "back": {"type": "string"}
                },
                "required": ["front", "back"]
            }
        }
    },
    "required": ["cards"]
}

FLASHCARD_PROMPT = '''
{count} flashcards in {language}, made from {notes}. The front
is a short question, the back a 1-2 line answer
'''