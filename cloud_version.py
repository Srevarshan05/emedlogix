# ✅ Groq-Powered Streamlit PDF Q&A App using LLaMA 4-Scout (text-based)
# 📦 Required: pip install streamlit pymupdf groq

import streamlit as st
import fitz  # PyMuPDF
from groq import Groq

# 1️⃣ Streamlit UI
st.set_page_config(page_title="Groq PDF Q&A", page_icon="📄")
st.title("📄 PDF Q&A with LLaMA 4-Scout via Groq 🧠")
st.markdown("Upload a PDF and ask a question. The LLaMA 4-Scout model will answer using the document text.")

# 2️⃣ Groq API setup
client = Groq(api_key="REMOVED_SECRET")
model_name = "meta-llama/llama-4-scout-17b-16e-instruct"

# 3️⃣ Upload and ask
pdf = st.file_uploader("Upload a PDF", type="pdf")
query = st.text_input("Ask a question based on the PDF:")

if pdf and query:
    with open("temp.pdf", "wb") as f:
        f.write(pdf.read())

    # 🧾 Extract text using PyMuPDF
    with fitz.open("temp.pdf") as doc:
        full_text = ""
        for page in doc:
            full_text += page.get_text()

    # 4️⃣ Prepare messages for Groq
    messages = [
        {"role": "system", "content": "You are a helpful assistant that answers questions from PDF documents."},
        {"role": "user", "content": f"Document: {full_text}\n\nQuestion: {query}"}
    ]

    # 5️⃣ Send request to Groq
    with st.spinner("🤖 Thinking with Groq LLaMA 4 Scout..."):
        try:
            response = client.chat.completions.create(
                model=model_name,
                messages=messages,
                temperature=0.2
            )
            st.success("✅ Answer:")
            st.markdown(response.choices[0].message.content)
        except Exception as e:
            st.error(f"❌ Groq API Error: {str(e)}")
