import streamlit as st
from vertexai.preview.generative_models import GenerativeModel, Image
import vertexai
import tempfile
import os

PROJECT_ID = ""
REGION = ""

vertexai.init(project=PROJECT_ID, location=REGION)

def generate_response(prompt, image_file):
    """
    Function to generate response based on a prompt and an image.

    Parameters:
    - prompt: The text prompt for generating the response.
    - image_file: The image file to be used in generating the response.

    Returns:
    - The generated response.
    """

    image = Image.load_from_file(image_file)
    generative_multimodal_model = GenerativeModel("models\gemini-1.0-pro-vision")
    response = generative_multimodal_model.generate_content([prompt, image])
    return response.candidates[0].content.parts[0].text    


def main():
    """
    Main function for running the Streamlit web application.
    """
    st.title("Vertex AI with Gemini Pro Vision")

    img = st.file_uploader("Upload an image")

    if img:
        temp_dir = tempfile.mkdtemp()
        path = os.path.join(temp_dir, img.name)
        with open(path, "wb") as f:
            f.write(img.getvalue())

    st.header(":violet[Question]")
    question = st.text_area(label="Enter your question")
    submit = st.button("Submit")

    if question and submit:
        response = generate_response(question, path)
        st.header("Answer")
        st.write(response)


if __name__ == "__main__":
    main()