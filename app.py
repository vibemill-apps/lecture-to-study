import gradio as gr
from openai import OpenAI
import os
from PIL import Image
import base64
import io
from utils import encode_image, build_messages

def generate_study_guide(image):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Please set the OPENAI_API_KEY secret in this Space's settings."
    try:
        client = OpenAI(api_key=api_key)
        # Convert PIL image to base64
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        messages = build_messages(img_str)
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            max_tokens=2000
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

with gr.Blocks() as demo:
    gr.Markdown("# SnapStudy: On-device Study Guide Generator from Lecture Photos")
    gr.Markdown("Upload a photo of your whiteboard, slides, or handwritten notes to instantly get a structured study guide with flashcards and practice questions.")
    with gr.Row():
        img_input = gr.Image(type="pil", label="Upload Lecture Photo")
        output = gr.Markdown(label="Study Guide")
    btn = gr.Button("Generate Study Guide")
    btn.click(fn=generate_study_guide, inputs=img_input, outputs=output)
    gr.Examples(examples=[["example_lecture1.jpg"], ["example_lecture2.jpg"]], inputs=img_input)

if __name__ == "__main__":
    demo.launch()
# trying
# nudge
# fix later
# tweak
# fix later
