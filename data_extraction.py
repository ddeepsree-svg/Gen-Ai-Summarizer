print("Gen AI Summarizer Project Started Successfully!")
print("Hello Deepasree!")
from youtube_transcript_api import YouTubeTranscriptApi

print("YouTube Transcript API is ready!")
video_id = "kqtD5dpn9C8"

print("Video ID:", video_id)
api = YouTubeTranscriptApi()

transcript = api.fetch(video_id)

for line in transcript:
    print(line.text)
    from youtube_transcript_api import YouTubeTranscriptApi

video_id = "kqtD5dpn9C8"

api = YouTubeTranscriptApi()
transcript = api.fetch(video_id)

text = ""

for line in transcript:
    text += line.text + "\n"

with open("transcript.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("Transcript extracted successfully!")
print("Transcript saved successfully!")
