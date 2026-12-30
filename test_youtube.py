import os
from dotenv import load_dotenv
from google import genai

# 1. Load GEMINI_API_KEY from your .env file
load_dotenv()

# 2. Initialize the Gemini client
client = genai.Client()

# 3. Test with any public YouTube video URL
youtube_url = "https://www.youtube.com/watch?v=aircAruvnKk"  # 3Blue1Brown: Neural Networks

print("Analyzing video... please wait.")

interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {"type": "video", "uri": youtube_url},
        {"type": "text", "text": "Give me a 3-sentence summary of this video with 3 key timestamps."},
    ],
)

print("\n--- SUMMARY ---")
print(interaction.output_text)