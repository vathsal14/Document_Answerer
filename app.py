import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai
from PyPDF2 import PdfReader
import os

# Load the .env file
load_dotenv()

# Retrieve the API key from the environment variable
GEMINI_API = os.getenv("GEMINI_API")
genai.configure(api_key=GEMINI_API)

# Streamlit app
st.title("DocGenius: Revolutionizing PDFs with AI")

# File uploader for PDF
pdf_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if pdf_file is not None:
    st.write("PDF file uploaded successfully!")
    pdf_reader = PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    
    st.write("Extracted text from PDF:")
    st.write(text[:500] + "...") # Display first 500 characters of extracted text

    # Text input for user prompt
    user_input = st.text_input("Enter your question about the PDF:")

    if user_input:
        # Combine PDF text and user question for the prompt
        full_prompt = f"Based on the following text from a PDF: {text}\n\nAnswer the following question: {user_input}"
        
        # Use the Gemini model to generate content
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(full_prompt)
        
        # Display the generated response
        st.write("Response from Gemini AI:")
        st.write(response.text)
    else:
        st.write("Please enter a question about the PDF.")
else:
    st.write("Please upload a PDF file to get started.")