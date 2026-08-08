from pathlib import Path
import requests

# Get the path to obsidian vault
vault = Path(r"C:\Users\zackk\Documents\Obsidan Vault 1 - Copy")


#print(vault)
#print(vault.exists())

# Get Journal Entries
daily_notes = vault / "Journal Entries"
note_text = ""
for note in daily_notes.glob("*.md"):
    print(note.name)
    print(note.read_text())
    note_text = note.read_text(encoding="utf-8")
    break # I only pull one note to practice

# Design the prompt for the model to use
prompt = f"""
Read the following Obsidian note.

Suggest:
1. A short summary
2. 3-5 useful tags
3. Important topics mentioned

Do not change the original note.

NOTE:
{note_text}
"""

# Makes a request to the ollama localhost.
response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "gemma3:4b",
        "prompt": prompt,
        "stream": False # Ollama waits until the entire response is finished before sending back the JSON Object
    }
)

result = response.json()

print(result["response"])
