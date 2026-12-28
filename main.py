from prompts import create_notes_prompt

# Read extracted transcript
with open("transcript.txt", "r", encoding="utf-8") as file:
    transcript = file.read()

# Generate AI prompt
notes_prompt = create_notes_prompt(transcript)

# Display the prompt
print("AI Prompt Created Successfully!")
print(notes_prompt)