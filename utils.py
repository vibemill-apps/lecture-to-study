def encode_image(image_path):
    with open(image_path, "rb") as f:
        import base64
        return base64.b64encode(f.read()).decode()

def build_messages(base64_image):
    return [
        {
            "role": "system",
            "content": "You are a helpful tutor. Given a photo of lecture notes, whiteboard, or slides, extract the content and create a structured study guide with key concepts, summaries, flashcards, and practice questions."
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Generate a study guide from this lecture photo."},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
            ]
        }
    ]