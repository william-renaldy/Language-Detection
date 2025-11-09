import streamlit as st
import pandas as pd
import tensorflow as tf
import pickle
from processor import Processor
from utility import LANGUAGES

processor = Processor()

with st.sidebar:
    st.header("Language Detector")

# Set page title and description
st.title("Language Detection App")
st.markdown(
    "This app uses a machine learning model to detect the language of a given text."
)

# Text input for user to enter text
text = st.text_input("",placeholder="Enter text here..")


# Predict button
if st.button("Predict"):

    predicted_language, description = processor.predict(text)


    # Display prediction result
    if not predicted_language:
        message = """
            The text you shared doesn't seem to represent an official Indian language. Please confirm with other sources! 🧐
        """
        st.warning(message)
        st.sidebar.warning(message)
    else:
        st.success(f"Predicted language: {predicted_language}")
        st.sidebar.info(description)

# Improve layout and add footer
st.markdown(
    """
    **Note:** This model may not be accurate for all types of text. It is trained on all official Indian languages.\n
    **Learn more about the language by checking** 👈🏻
    """
)
