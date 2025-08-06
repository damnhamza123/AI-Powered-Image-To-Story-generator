import gradio as gr

def create_ui(generate_story_fn):
# ----------------------------------------------
    custom_css = """
    body {
        background-color: #f5f5f5;
        font-family: 'Segoe UI', sans-serif;
    }

    h1, .gr-markdown {
        color: #333;
        text-align: center;
        font-weight: bold;
        margin-bottom: 20px;
    }

    .gr-button {
        background: linear-gradient(45deg, #5b86e5, #36d1dc);
        color: white;
        font-weight: bold;
        padding: 10px 16px;
        border-radius: 10px;
        font-size: 16px;
        transition: background 0.3s ease;
    }

    .gr-button:hover {
        background: linear-gradient(45deg, #3a65c2, #1cb5e0);
    }

    .gr-textbox textarea {
        background-color: #fcfcfc;
        font-family: 'Courier New', monospace;
        font-size: 14px;
    }

    .gr-image {
        border-radius: 12px;
        border: 2px solid #e0e0e0;
    }

    .gr-dropdown {
        font-size: 14px;
    }
    """

    #  Define the UI Components inside Gradio Blocks
    # =========================================================
    with gr.Blocks(css=custom_css) as app:

        # ----------------------
        # 🏷️ Title
        # ----------------------
        gr.Markdown("# 🎨 Image-to-Audio Story Generator 🎧")

        #  Layout Row
        # ----------------------
        with gr.Row():

            # Left Column - User Inputs
            # ===============================
            with gr.Column(scale=1):

                #  Image Upload Input
                image_input = gr.Image(
                    type="pil", 
                    label="📷 Upload Image", 
                )

                genre = gr.Dropdown(["Science Fiction", "Fantasy", "Mystery", "Romance"], label="🎭 Genre")
                setting = gr.Dropdown(["Future", "Medieval times", "Modern day", "Alternate reality"],
                                      label="🌍 Setting")
                continent = gr.Dropdown(["North America", "Europe", "Asia", "Africa", "Australia"], label="🗽 Continent")
                tone = gr.Dropdown(["Serious", "Light-hearted", "Humorous", "Dark"], label="🎭 Tone")
                theme = gr.Dropdown(["Self-discovery", "Redemption", "Love", "Justice"], label="🔍 Theme")
                conflict = gr.Dropdown([
                    "Person vs. Society", "Internal struggle", "Person vs. Nature", "Person vs. Person"
                ], label="⚔ Conflict Type")
                twist = gr.Dropdown([
                    "Plot twist", "Hidden identity", "Unexpected ally/enemy", "Time paradox"
                ], label="🔀 Mystery/Twist")

                # Ending Style Dropdown
                ending = gr.Dropdown(
                    choices=["Happy", "Bittersweet", "Open-ended", "Tragic"],
                    label="🎬 Select Ending Style",
                    value="Happy",
                    interactive=True
                )

                #  Generate Button
                generate_btn = gr.Button("🎨 Generate Story")

            # ===============================
            # 📤 Right Column - Outputs
            # ===============================
            with gr.Column(scale=2):

                #  Caption Output
                caption_output = gr.Textbox(
                    label="📜 Image Caption",
                    lines=2,
                    placeholder="Generated description of the image will appear here."
                )

                # Story Output
                story_output = gr.Textbox(
                    label="📖 Generated Story",
                    lines=10,
                    placeholder="The short story will be displayed here."
                )

                #  Audio Output
                audio_output = gr.Audio(
                    label="🎧 Listen to Story",
                    interactive=False
                )

        #  Connect Button to Processing Function
        # ====================================
        generate_btn.click(
            fn=generate_story_fn,
            inputs=[image_input,genre, setting, continent, tone, theme, conflict, twist, ending],
            outputs=[caption_output, story_output, audio_output]
        )

    # Return the Gradio app instance
    return app