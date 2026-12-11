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
Generate exactly {count} flashcards in {language} from the lecture notes below.
Each card must have a short question on "front" and a 1-2 line answer on "back".
Cover definitions, key terms, comparisons, and examples from the notes so that you produce all {count} cards.

Notes:
{notes}
'''

QUIZ_SCHEMA = {
    "type": "object",
    "properties":{
        "questions":{
            "type": "array",
            "items": {
                "type": "object",
                "properties":{
                    "question": {"type": "string"},
                    "options": {
                        "type": "array",
                        "items": {"type": "string"}
                    },
                    "correct_index":{"type": "integer"},
                    "explanation": {"type": "string"}
                }
            }
        }
    },
    "required": ["questions"]
}

QUIZ_PROMPT = """
Generate {count} multiple-choice quiz questions in {language} from the lecture notes below.
• Each question must have 4 options, with only one clear correct answer
• Set "correct_index" to the 0-based index (0, 1, 2, or 3) of the right option
• Write a short 1-2 line "explanation" stating why that option is correct
• Cover different concepts, terms, and examples from the notes
• Do not generate fewer or more than {count} questions

Notes:
{notes}
"""