import streamlit as st
from context_engineering.api import ContextEngineeringFramework
from context_engineering.chunking import chunk_text
from context_engineering.semantic_search import SemanticSearch
from transformers import pipeline
import PyPDF2
import io

# Initialize the framework and semantic search
framework = ContextEngineeringFramework()
semantic_search = SemanticSearch()

st.title("Enterprise Knowledge Bot")

# Load Hugging Face Flan-T5 model for Q&A
qa = pipeline("text2text-generation", model="google/flan-t5-base")

def extract_pdf_text(file):
    reader = PyPDF2.PdfReader(io.BytesIO(file.read()))
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def call_hf_llm(question, context):
    prompt = f"Context: {context}\nQuestion: {question}\nAnswer:"
    result = qa(prompt, max_length=128)
    return result[0]['generated_text']

# Document upload
uploaded_files = st.file_uploader("Upload company documents", type=["txt", "pdf", "docx"], accept_multiple_files=True)
if uploaded_files:
    with st.spinner("Processing documents and creating embeddings..."):
        for file in uploaded_files:
            if file.name.lower().endswith(".pdf"):
                content = extract_pdf_text(file)
            else:
                content = file.read().decode("utf-8", errors="ignore")
            
            # Chunk the document for RAG with larger chunks for better context
            chunks = chunk_text(content, chunk_size=500, overlap=100)
            
            # Add chunks to semantic search index
            semantic_search.add_chunks(chunks)
            
            # Also store in original framework for compatibility
            doc = {"title": file.name, "content": content}
            framework.add_fact(doc)
    st.success("Documents uploaded, chunked, and indexed for semantic search!")

# Question input
question = st.text_input("Ask a question about your company documents:")
if question:
    if len(semantic_search.text_chunks) > 0:
        # Use RAG: retrieve most relevant chunks
        relevant_chunks = semantic_search.search(question, top_k=5)
        context_text = "\n".join(relevant_chunks)
        st.info(f"Found {len(relevant_chunks)} relevant chunks from your documents.")
        
        # Debug: Show what chunks were found (optional - remove if not needed)
        with st.expander("Debug: View retrieved chunks"):
            for i, chunk in enumerate(relevant_chunks):
                st.write(f"**Chunk {i+1}:**")
                st.write(chunk[:200] + "..." if len(chunk) > 200 else chunk)
                st.write("---")
    else:
        # Fallback to original method if no chunks indexed
        context = framework.long_term.select()
        context_text = "\n".join([doc["content"] for doc in context])
        context_text = context_text[:2000]
    
    answer = call_hf_llm(question, context_text)
    st.markdown("### Answer")
    st.write(answer)
