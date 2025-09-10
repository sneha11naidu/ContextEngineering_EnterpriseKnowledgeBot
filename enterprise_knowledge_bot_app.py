import streamlit as st
from context_engineering.api import ContextEngineeringFramework
import google.generativeai as genai

# Initialize the framework
framework = ContextEngineeringFramework()

st.title("Enterprise Knowledge Bot")

# Set Gemini API key
GEMINI_API_KEY = "AIzaSyCtnyKttrUglryAEpSSBkOanuHshcTGAPk"
genai.configure(api_key=GEMINI_API_KEY)

def call_gemini_llm(question, context):
    prompt = f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
    model = genai.GenerativeModel("models/gemini-pro")
    response = model.generate_content(prompt)
    return response.text

# Document upload
uploaded_files = st.file_uploader("Upload company documents", type=["txt", "pdf", "docx"], accept_multiple_files=True)
if uploaded_files:
    for file in uploaded_files:
        content = file.read().decode("utf-8", errors="ignore")  # For txt files; add PDF/DOCX parsing as needed
        doc = {"title": file.name, "content": content}
        framework.add_fact(doc)
    st.success("Documents uploaded and stored!")

# Question input
question = st.text_input("Ask a question about your company documents:")
if question:
    context = framework.long_term.select()
    context_text = "\n".join([doc["content"] for doc in context])
    answer = call_gemini_llm(question, context_text)
    st.markdown("### Answer")
    st.write(answer)
    st.markdown("#### Relevant Context")
    st.write(context_text)
