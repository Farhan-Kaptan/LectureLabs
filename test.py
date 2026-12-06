import gemini_client

client = gemini_client.get_client()

print(gemini_client.extract_notes(client,"https://youtu.be/excAOvwF_Wk?si=R74nooR5V5zsFjTe", "Beginner", "English", []))