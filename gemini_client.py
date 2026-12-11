from dotenv import load_dotenv
import os
from google import genai
import time, json
import config
import copy

# ----------------------------- get_client() ----------------------------
def get_client():
    load_dotenv()
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        return None
    return genai.Client(api_key=key)

# ----------------------------- video_part() ----------------------------
def video_part(youtube_link):
    return {"type": "video",
            "uri": youtube_link}

# ----------------------------- call_gemini() ----------------------------
def call_gemini(client, contents, log, step, schema = None):
    start = time.time()

    if schema is None:
        interaction = client.interactions.create(
            model = config.MODEL,
            input = contents
        )
    else:
        interaction = client.interactions.create(
            model = config.MODEL,
            input = contents,
            response_format={
                "type": "text",
                "mime_type": "application/json",
                "schema": schema
            }
        ) 

    seconds = round(time.time() - start, 2)

    log.append({
        "step": step,
        "seconds": seconds,
        "input_tokens": interaction.usage.total_input_tokens,
        "output_tokens": interaction.usage.total_output_tokens
    })

    if schema is None:
        return interaction.output_text
    else:
        return json.loads(interaction.output_text)

# ----------------------------- extract_notes() ----------------------------
def extract_notes(client, youtube_link, level, language, log):
    prompt = config.NOTES_PROMPT.format(level = level, language = language)
    input_list = [video_part(youtube_link), {"type": "text", "text": prompt}]
    return call_gemini(client, input_list, log, "notes", config.NOTES_SCHEMA)

# ----------------------------- make_flashcards() --------------------------
def make_flashcards(client, notes, count, language, log):
    prompt = config.FLASHCARD_PROMPT.format(count = count, language = language, notes = json.dumps(notes))
    schema = copy.deepcopy(config.FLASHCARD_SCHEMA)
    schema["properties"]["cards"]["minItems"] = count
    schema["properties"]["cards"]["maxItems"] = count
    result = call_gemini(client, prompt,log, "flashcards", schema)
    return result["cards"]

# ----------------------------- make_quiz() --------------------------
def make_quiz(client, notes, count, language, log):
    prompt = config.QUIZ_PROMPT.format(count = count, language = language, notes = json.dumps(notes))
    schema = copy.deepcopy(config.QUIZ_SCHEMA)
    schema["properties"]["questions"]["minItems"] = count
    schema["properties"]["questions"]["maxItems"] = count
    result = call_gemini(client, prompt, log, "quiz", schema)
    return result["questions"]