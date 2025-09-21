import gradio as gr
import requests 
import io
from PIL import Image

API_URL = " HUGGING_FACEAPI "
headers = {"Authorization": "Bearer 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"}

def query(payload):
    response = requests.post(API_URL, headers=headers, json=payload)
    if response.status_code != 200:
        raise ValueError(f"API request failed with status code {response.status_code}: {response.text}")
    return response.content

def generate_image(prompt):
    try:
        image_bytes = query({"inputs": prompt})
        if not image_bytes:
            raise ValueError("No image data received.")
        image = Image.open(io.BytesIO(image_bytes))
        return image
    except Exception as e:
        print(f"Error generating image: {e}")
        return None  # or return a placeholder image




html_text = """
<h1>Welcome to first tried model </h1>
<p>Kashish Raheja <strong>HTML</strong></p>
"""

iface = gr.Interface(fn=lambda: html_text, inputs=[], outputs="html")
iface.launch(share=True)

demo = gr.Interface(
    fn=generate_image,
    inputs="text",
    outputs="image",
)

demo.launch(share=True)

