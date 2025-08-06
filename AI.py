import os
import gradio as gr
from transformers import pipeline
from gtts import gTTS
from together import Together
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API Key
TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY")
if not TOGETHER_API_KEY:
    raise ValueError("🚨 API key not found! Ensure your .env file is set up correctly.")

# Initialize Together AI client
client = Together(api_key=TOGETHER_API_KEY)


# Image-to-text functiogradio app.pygn
def img2txt(image) -> str:
    captioning_model = pipeline("image-to-text", model="Salesforce/blip-image-captioning-base")
    text = captioning_model(image, max_new_tokens=20)[0]["generated_text"]
    return text


# Text-to-story function
def txt2story(prompt, genre, setting, continent, tone, theme, conflict, twist, ending) -> str:
    story_prompt = f"Write a short, realistic story of no more than 250 words based on the following prompt: {prompt}"

    stream = client.chat.completions.create(
        model="meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo",
        messages=[
            {"role": "system", "content": '''
                As an experienced short story writer, create a realistic and compelling story based on the given prompt.
                 Focus on developing well-rounded characters, a plausible setting, and authentic dialogue. 
                Make sure the story feels grounded in reality, avoiding overly fantastical elements or clichés. 
                Emphasize human emotions, motivations, and actions in a way that feels true to life. 
                Keep the story concise, and ensure it does not exceed 250 words.
                '''},
            {"role": "user", "content": story_prompt}
        ],

    top_k=5, top_p=0.8, temperature=1.5,
        stream=True
    )

    story = ''.join(chunk.choices[0].delta.content for chunk in stream)
    return story


# Text-to-speech function
def txt2speech(story: str) -> str:
    tts = gTTS(text=story, lang='en')
    audio_path = "audio_story.mp3"
    tts.save(audio_path)
    return audio_path


# Full function to process image and generate story
def generate_story(image, genre, setting, continent, tone, theme, conflict, twist, ending):
    try:
        caption = img2txt(image)
        story = txt2story(caption, genre, setting, continent, tone, theme, conflict, twist, ending)
        audio_file = txt2speech(story)
        return caption, story, audio_file
    except Exception as e:
        return str(e), "", ""


# Gradio Interface
with gr.Blocks() as app:
    gr.Markdown("# 🎨 Image-to-Audio Story Generator 🎧")

    with gr.Row():
        with gr.Column():
            image_input = gr.Image(type="pil", label="📷 Upload Image")
            genre = gr.Dropdown(["Science Fiction", "Fantasy", "Mystery", "Romance"], label="🎭 Genre")
            setting = gr.Dropdown(["Future", "Medieval times", "Modern day", "Alternate reality"], label="🌍 Setting")
            continent = gr.Dropdown(["North America", "Europe", "Asia", "Africa", "Australia"], label="🗺️ Continent")
            tone = gr.Dropdown(["Serious", "Light-hearted", "Humorous", "Dark"], label="🎭 Tone")
            theme = gr.Dropdown(["Self-discovery", "Redemption", "Love", "Justice"], label="🔍 Theme")
            conflict = gr.Dropdown(
                ["Person vs. Society", "Internal struggle", "Person vs. Nature", "Person vs. Person"],
                label="⚔️ Conflict Type")
            twist = gr.Dropdown(["Plot twist", "Hidden identity", "Unexpected ally/enemy", "Time paradox"],
                                label="🔀 Mystery/Twist")
            ending = gr.Dropdown(["Happy", "Bittersweet", "Open-ended", "Tragic"], label="🎬 Ending")
            generate_btn = gr.Button("🎨 Generate Story")

        with gr.Column():
            caption_output = gr.Textbox(label="📜 Image Caption")
            story_output = gr.Textbox(label="📖 Generated Story", lines=10)
            audio_output = gr.Audio(label="🎧 Audio Story")

    generate_btn.click(generate_story,
                       inputs=[image_input,continent,setting,genre, tone,theme,conflict, twist,ending],
                       outputs=[caption_output, story_output, audio_output])

# Run Gradio App
app.launch()
