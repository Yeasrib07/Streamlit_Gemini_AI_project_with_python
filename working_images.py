
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
from PIL import Image

#loading the environment variable
load_dotenv()

my_api_key = os.getenv("GEMINAI_API_KEY")

#initializing a client
client = genai.Client(api_key = my_api_key)

images = st.file_uploader(
    "Upload the photos of your note",type=['jpg','jpeg','png'],accept_multiple_files = True 
                                         
)
print(type(images))



if images:

    pil_image = []

    for img in images:
        pil_img = Image.open(img)
        pil_image.append(pil_img)

    prompt = """Summarize the picture in note format at max 100 words,Make sure to add necessary markdown to differentiate section"""
    
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [pil_image,prompt ]
        )

    st.markdown(response.text)