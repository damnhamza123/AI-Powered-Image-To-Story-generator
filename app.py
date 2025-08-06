import os

from dotenv import load_dotenv
from gtts import gTTS
from together import Together
from transformers import pipeline

# Load environment variables
load_dotenv()
TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY")

if not TOGETHER_API_KEY:
    raise ValueError("🚨 API key not found! Ensure your .env file is set up correctly.")

# Initialize Together AI client
client = Together(api_key=TOGETHER_API_KEY)

# ===== Functions =====
def img2txt(image) -> str:
    captioning_model = pipeline("image-to-text", model="Salesforce/blip-image-captioning-base")
    text = captioning_model(image, max_new_tokens=20)[0]["generated_text"]
    return text

def txt2story(prompt, genre, setting, continent, tone, theme, conflict, twist, ending) -> str:
    story_prompt = f"""Based on the image description: '{prompt}', 
    create a story according to image '{prompt}' 
    and end with a {ending} ending."""

    stream = client.chat.completions.create(
        model="meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert short story writer. Write an imaginative, emotionally engaging story in fewer than 250 words. "
                    "Ensure the story has a clear setting, character(s), a central conflict, and a satisfying resolution. "
                    "Adapt the story style based on the tone, genre, and theme provided."
                )
            },
            {
                "role": "user",
                "content": story_prompt
    }
    ],
        top_k=5, top_p=0.8, temperature=1.5,
        stream=True
    )

    story = ''.join(chunk.choices[0].delta.content for chunk in stream)
    return story

def txt2speech(story: str) -> str:
    tts = gTTS(text=story, lang='en')
    audio_path = "audio_story.mp3"
    tts.save(audio_path)
    return audio_path

def generate_story(image,genre, setting, continent, tone, theme, conflict, twist, ending):
    try:
        caption = img2txt(image)
        story = txt2story(caption,genre, setting, continent, tone, theme, conflict, twist, ending)
        audio_file = txt2speech(story)
        return caption, story, audio_file
    except Exception as e:
        return str(e), "", ""

# ===== Load Frontend =====
from frontend import create_ui

app = create_ui(generate_story)
app.launch()