# Vision-Language Model (VLM) PDF Q\&A System

This project showcases two implementations of a smart PDF Question & Answering system using Vision-Language Models (VLMs). It allows users to upload a PDF and ask natural language questions about its contents.

### Versions:

1. **Local Version**: Uses `Qwen2.5-VL-7B` served through **LM Studio** on your own system (offline).
2. **Cloud Version**: Uses `meta-llama/llama-4-scout-17b-16e` served via the **Groq API** (online).

These models are capable of combining both vision and language understanding to interpret and reason about document contents, offering responses to questions based on the visual and textual information in the document.

---

## Tech Stack Comparison

| Component             | LM Studio Version             | Groq Version                     |
| --------------------- | ----------------------------- | -------------------------------- |
| Model                 | Qwen/Qwen2.5-VL-7B            | meta-llama/llama-4-scout-17b-16e |
| Interface             | Streamlit                     | Streamlit                        |
| PDF Handling          | PyMuPDF                       | pdf2image + PIL                  |
| Language Model Access | LM Studio (OpenAI-compatible) | Groq (cloud API)                 |
| Reasoning Capability  | Vision + Text                 | Vision + Text                    |

---

## Workflow Overview

### LM Studio Version (Runs Locally, Offline)

1. User uploads a PDF via Streamlit interface.
2. The first page or entire PDF is read directly (no image conversion needed).
3. User enters a question related to the document.
4. The app sends a `POST` request to LM Studio's local endpoint (`http://localhost:1234/v1/chat/completions`).
5. Qwen2.5-VL-7B processes the document and question.
6. The answer is displayed directly in the Streamlit interface.

### Groq Version (Runs with Cloud API)

1. User uploads a PDF via Streamlit interface.
2. The first page of the PDF is converted to an image (PNG format).
3. The user enters a question related to the document.
4. The image is base64-encoded and sent along with the question to Groq's `chat.completions` API.
5. The `LLaMA 4-Scout` model processes the image + question.
6. The answer is returned from Groq and displayed in the Streamlit interface.

---

## Features

* **Visual Understanding**: Both versions use powerful models that understand layout, tables, and images in documents.
* **Natural Language QA**: Users can ask questions in plain English.
* **Dual Mode**: Offline (LM Studio) or Cloud (Groq) versions available.
* **Streamlit UI**: Intuitive user interface for uploading PDFs and displaying results.
* **No LangChain Dependency**: Clean implementation without unnecessary libraries.

---

## Project Directory Structure

```
project/
│
├── app.py               # Local LM Studio version (Qwen)
├── cloud_version.py     # Groq API version (LLaMA4)
├── temp.pdf             # Temporarily saved uploaded PDF
├── page1.png            # Converted first page image (Groq only)
├── README.md            # Project documentation
└── requirements.txt     # Python dependencies
```

---

## Pros and Cons of Each Version

| Feature                    | LM Studio (Local) | Groq (Cloud)                  |
| -------------------------- | ----------------- | ----------------------------- |
| Works Offline              | Yes               | No                            |
| Needs GPU                  | Yes               | No                            |
| Handles Full PDFs Directly | Yes               | No (image of first page only) |
| Setup Complexity           | Medium            | Very Easy                     |
| Internet Required          | No                | Yes                           |
| Cost                       | Free              | Free Tier (with limits)       |
| Customization Level        | High              | Low                           |

---

## Setup Instructions

### LM Studio Version:

1. Download and install [LM Studio](https://lmstudio.ai).
2. Download the Qwen2.5-VL-7B model.
3. In LM Studio, go to "Settings" and enable OpenAI-compatible API.
4. Install dependencies:

```bash
pip install streamlit torch torchvision transformers pymupdf
```

5. Run the app:

```bash
streamlit run app.py
```

### Groq Version:

1. Ensure you have `poppler` installed (for Windows, add it to PATH).
2. Install dependencies:

```bash
pip install streamlit pdf2image pillow groq
```

3. Replace your Groq API Key in the script:

```python
client = Groq(api_key="your_key_here")
```

4. Run the app:

```bash
streamlit run cloud_version.py
```

---

## Relevance for Interview / Career Use

This project demonstrates real-world usage of modern LLMs and VLMs, highlighting:

* Local and cloud-based inference strategies.
* Integration of PDF/document understanding.
* Hands-on knowledge of LM Studio and Groq APIs.
* Prompt engineering and reasoning over visual inputs.

It's an excellent addition to a portfolio or to discuss in interviews when asked about your experience with AI and document processing.

---

## Future Ideas

* Multi-page PDF summarization and reasoning.
* Integration with OCR for scanned PDFs.
* Embedding-based similarity search for long documents.
* Web or mobile UI frontend using React or Flutter.
* Dockerized deployment or API-based interface.

---
