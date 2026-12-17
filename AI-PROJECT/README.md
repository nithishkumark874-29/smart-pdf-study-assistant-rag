# 📚 Smart PDF Study Assistant (RAG)

**Internship Domain:** Artificial Intelligence  
**Intern Name:** Nithish Kumar K  
**Candidate ID:** GFX-2026-2091  
**Organization:** Growfinix  

---

## 📌 Project Overview
The **Smart PDF Study Assistant** is a Retrieval-Augmented Generation (RAG) web application built with Python and Streamlit. It allows students and researchers to upload multiple PDF documents (such as lecture notes, research papers, or textbooks) and ask natural-language questions. The system retrieves the most relevant sections using vector similarity search and generates accurate, grounded answers complete with **document and page-level source citations**.

---

## 🛠️ Tech Stack & Architecture
- **Frontend UI:** Streamlit
- **PDF Parsing:** PyPDF (`PdfReader`)
- **Embeddings:** Google Gemini `text-embedding-004`
- **Vector Database:** FAISS (`IndexFlatIP` with L2-normalized vectors for cosine similarity)
- **LLM Generation:** Google Gemini `gemini-2.5-flash`

### How It Works (RAG Pipeline)
1. **Ingestion & Chunking:** Extracts text page-by-page from uploaded PDFs and splits it into overlapping 800-character chunks while preserving filename and page metadata.
2. **Embedding & Indexing:** Converts text chunks into dense vector embeddings and stores them in a local FAISS vector index.
3. **Semantic Retrieval:** Embeds the user's question and retrieves the top-4 most relevant chunks via cosine similarity.
4. **Grounded Generation:** Passes the retrieved context to `gemini-2.5-flash` to synthesize an accurate answer with inline page citations and expandable source snippets.

---

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/growfinix-ai-project.git
   cd growfinix-ai-project