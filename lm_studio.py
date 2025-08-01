import streamlit as st
import requests
from pypdf import PdfReader
from langchain.schema import HumanMessage, AIMessage
from langchain.memory import ChatMessageHistory


LM_STUDIO_URL = "http://127.0.0.1:1234/v1/chat/completions"

HEADERS = {
    "Content-Type": "application/json"
}

memory = ChatMessageHistory()


def extract_text_from_pdf(uploaded_file):
    try:
        reader = PdfReader(uploaded_file)
        text = ''
        for page in reader.pages:
            page_text = page.extract_text() or ''  # Handle pages with no text
            text += page_text
        return text
    except Exception as e:
        return f"Error extracting PDF text: {str(e)}"

def query_llm(messages):
    payload = {
        "model": "mistralai/Mistral-7B-Instruct-v0.3",
        "messages": messages,
        "temperature": 0.3,
        "max_tokens": 1024
    }
    try:
        response = requests.post(LM_STUDIO_URL, headers=HEADERS, json=payload)
        if response.status_code != 200:
            print(f"Error: HTTP {response.status_code} - {response.text}")
            return f"Error: Failed to get response from LLM server (Status: {response.status_code})"
        
        result = response.json()
        print("API Response:", result)  # Debug: Print full response for inspection
        
        try:
            return result['choices'][0]['message']['content']
        except KeyError as e:
            print(f"KeyError: {e} - Response does not contain expected key")
            return f"Error: Invalid response format from LLM server - {result}"
    except Exception as e:
        print(f"Request error: {str(e)}")
        return f"Error: Failed to connect to LLM server - {str(e)}"

# ----------------------
# Streamlit UI
# ----------------------
st.set_page_config(page_title="📄 PDF Q&A with Qwen 2.5 VL", layout="centered")
st.title("📄 PDF Question Answering - Qwen 2.5 VL")

# Upload PDF
uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

if uploaded_file:
    pdf_text = extract_text_from_pdf(uploaded_file)
    
    if pdf_text.startswith("Error"):
        st.error(pdf_text)
    else:
        # Display extracted content (optional)
        with st.expander("📃 Show extracted PDF content"):
            st.write(pdf_text)

        # User input
        user_query = st.text_input("Ask a question about the PDF:")

        if user_query:
            # Add user message to memory
            memory.add_user_message(user_query)

            # Combine history and current query
            history = memory.messages[:-1]  # Exclude current query
            context = [{"role": "system", "content": "You are an assistant answering questions about the uploaded PDF."}]

            for msg in history:
                role = "user" if isinstance(msg, HumanMessage) else "assistant"
                context.append({"role": role, "content": msg.content})

            # Append current question with PDF context
            context.append({"role": "user", "content": f"{user_query}\n\nReference PDF:\n{pdf_text}"})

            # Query LLM
            answer = query_llm(context)

            # Add assistant reply to memory
            memory.add_ai_message(answer)

            # Display result
            st.markdown("### 🧠 Answer:")
            st.write(answer)

            # Optional: Show full memory
            with st.expander("🕓 Conversation History"):
                for msg in memory.messages:
                    role = "🧑 You" if isinstance(msg, HumanMessage) else "🤖 AI"
                    st.write(f"**{role}:** {msg.content}")