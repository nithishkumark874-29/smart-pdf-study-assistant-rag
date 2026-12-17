import streamlit as st
import numpy as np
from pypdf import PdfReader
from google import genai
from google.genai import types

# Page Configuration
st.set_page_config(
    page_title="Smart PDF Study Assistant (RAG)",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Smart PDF Study Assistant (RAG)")
st.caption("Growfinix AI Internship Project | Candidate ID: GFX-2026-2091")

# Sidebar for API Key and File Upload
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input(
        "Enter your Gemini API Key",
        type="password",
        help="Get a free API key from Google AI Studio (aistudio.google.com)"
    )
    st.markdown("[Get a free Gemini API Key](https://aistudio.google.com/apikey)")

    st.divider()
    st.header("📄 Upload Lecture Notes")
    uploaded_files = st.file_uploader(
        "Upload one or more PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )
    process_btn = st.button("Process & Index PDFs", type="primary", use_container_width=True)


def extract_chunks_from_pdfs(files, chunk_size=4000, overlap=300):
    """Extracts text page-by-page from PDFs and splits into overlapping chunks with metadata."""
    chunks = []
    for file in files:
        reader = PdfReader(file)
        for page_num, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            text = " ".join(text.split())
            if not text:
                continue

            start = 0
            while start < len(text):
                end = start + chunk_size
                chunk_text = text[start:end]
                chunks.append({
                    "text": chunk_text,
                    "source": file.name,
                    "page": page_num
                })
                start += chunk_size - overlap
    return chunks


def get_embeddings(client, texts):
    """Generates normalized embeddings using Gemini gemini-embedding-001."""
    vectors = []
    batch_size = 50
    for i in range(0, len(texts), batch_size):
        batch = texts[i:i + batch_size]
        response = client.models.embed_content(
            model="gemini-embedding-001",
            contents=batch
        )
        for emb in response.embeddings:
            vectors.append(emb.values)

    arr = np.array(vectors, dtype="float32")
    # L2-normalize vectors for cosine similarity
    norms = np.linalg.norm(arr, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return arr / norms


def search_similar_chunks(embeddings, query_vec, k=4):
    """Finds the top-k most similar chunks using NumPy cosine similarity."""
    scores = embeddings @ query_vec[0]
    top_k = min(k, len(scores))
    top_indices = np.argsort(scores)[::-1][:top_k]
    return top_indices


# Initialize Session State
if "embeddings" not in st.session_state:
    st.session_state.embeddings = None
if "chunks" not in st.session_state:
    st.session_state.chunks = []
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Process PDFs on Button Click
if process_btn:
    if not api_key:
        st.sidebar.error("Please enter your Gemini API key first.")
    elif not uploaded_files:
        st.sidebar.error("Please upload at least one PDF file.")
    else:
        with st.spinner("Extracting text and generating embeddings..."):
            try:
                client = genai.Client(api_key=api_key)
                chunks = extract_chunks_from_pdfs(uploaded_files)
                if not chunks:
                    st.sidebar.error("No readable text found in the uploaded PDFs.")
                else:
                    texts = [c["text"] for c in chunks]
                    embeddings = get_embeddings(client, texts)

                    st.session_state.chunks = chunks
                    st.session_state.embeddings = embeddings
                    st.session_state.chat_history = []
                    st.sidebar.success(f"Indexed {len(chunks)} text chunks from {len(uploaded_files)} PDF(s)!")
            except Exception as e:
                st.sidebar.error(f"Error processing PDFs: {e}")

# Main Chat Interface
if st.session_state.embeddings is None:
    st.info("👈 Enter your Gemini API key and upload your lecture PDFs in the sidebar to begin.")
else:
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if "sources" in msg and msg["sources"]:
                with st.expander("📌 View Retrieved Source Citations"):
                    for src in msg["sources"]:
                        st.markdown(f"**{src['source']} — Page {src['page']}**")
                        st.caption(f"\"{src['text'][:300]}...\"")

    user_query = st.chat_input("Ask a question about your uploaded lecture notes...")
    if user_query:
        if not api_key:
            st.error("Please keep your Gemini API key entered in the sidebar.")
        else:
            st.session_state.chat_history.append({"role": "user", "content": user_query})
            with st.chat_message("user"):
                st.markdown(user_query)

            with st.chat_message("assistant"):
                with st.spinner("Searching notes and generating answer..."):
                    try:
                        client = genai.Client(api_key=api_key)
                        q_emb = get_embeddings(client, [user_query])
                        top_indices = search_similar_chunks(st.session_state.embeddings, q_emb, k=4)

                        retrieved = [st.session_state.chunks[idx] for idx in top_indices]
                        context_blocks = [
                            f"[{c['source']}, Page {c['page']}]\n{c['text']}"
                            for c in retrieved
                        ]
                        context_str = "\n\n---\n\n".join(context_blocks)

                        prompt = f"""You are a helpful academic study assistant. Answer the student's question strictly using the provided lecture note excerpts below. 
If the answer is not in the context, state clearly that the uploaded notes do not contain that information.
Cite the document name and page number inline when referencing facts (e.g., [notes.pdf, Page 3]).

Context:
{context_str}

Student Question: {user_query}
"""
                        response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=prompt,
                            config=types.GenerateContentConfig(temperature=0.2)
                        )
                        answer = response.text

                        st.markdown(answer)
                        with st.expander("📌 View Retrieved Source Citations"):
                            for src in retrieved:
                                st.markdown(f"**{src['source']} — Page {src['page']}**")
                                st.caption(f"\"{src['text'][:300]}...\"")

                        st.session_state.chat_history.append({
                            "role": "assistant",
                            "content": answer,
                            "sources": retrieved
                        })
                    except Exception as e:
                        st.error(f"Error generating answer: {e}")
