# Learning Log & Progress Tracking — Smart PDF Study Assistant (RAG)

**Intern:** Nithish Kumar K  
**Candidate ID (C.ID):** GFX-2026-2091  
**Domain:** Artificial Intelligence  
**Program:** Growfinix Internship Program  
**Repository:** https://github.com/nithishkumark874-29/smart-pdf-study-assistant-rag  

---

## Overview

This document tracks my learning milestones, technical concepts mastered, challenges resolved, and implementation progress while building the **Smart PDF Study Assistant (RAG)** for **Task 2: Learning Documentation & Progress Tracking**.

---

## 1. Key Technical Concepts Learned

### Retrieval-Augmented Generation (RAG)
- Understood why LLMs benefit from grounding responses in retrieved document context rather than relying solely on pretrained knowledge.
- Learned the end-to-end RAG workflow: **PDF Ingestion → Text Chunking → Vector Similarity Search → Prompt Augmentation → Grounded Generation with Citations**.

### PDF Processing (`pypdf`)
- Extracted raw text from uploaded PDF documents on a per-page basis while preserving page numbers for accurate source citations.
- Handled multi-page lecture notes and real-world documents (`NITHISH _OfferLetter.pdf`).

### Lightweight Similarity Search (`numpy`)
- Implemented vector-based similarity scoring using **NumPy** to identify the most relevant document chunks for each user question without requiring heavy external vector databases.

### Generative AI Integration (`google-genai`)
- Integrated **Google Gemini** via the `google-genai` SDK using user-provided API keys entered securely in the sidebar (masked input).
- Engineered prompts that instruct Gemini to answer strictly from the retrieved context and cite the exact filename and page number.

### Interactive Web UI (`streamlit`)
- Built a clean, responsive chat-style web application (`app.py`) with:
  - Sidebar configuration for API key entry and PDF uploads (`Process & Index PDFs` button)
  - Chat message history distinguishing user queries from assistant responses
  - Expandable **View Retrieved Source Citations** sections showing the exact supporting excerpt and page number

---

## 2. Progress Log

| Stage | Milestone | Outcome |
| :--- | :--- | :--- |
| **1. Setup & Dependencies** | Configured Python environment and installed `streamlit`, `pypdf`, `numpy`, and `google-genai`. | Local environment ready for development and testing. |
| **2. Core RAG Pipeline** | Implemented PDF text extraction, chunking, NumPy similarity retrieval, and Gemini answer generation. | Successfully answered questions grounded in uploaded PDFs. |
| **3. UI & Citations** | Built Streamlit chat interface with sidebar controls and expandable source citation cards. | Verified clean UI running locally at `http://localhost:8503/`. |
| **4. Testing & Validation** | Tested multi-question Q&A on `NITHISH _OfferLetter.pdf` (Candidate ID, role, start date, duration). | Confirmed accurate answers (`GFX-2026-2091`, Artificial Intelligence, `07/12/2026`, 1 month) with page-level citations. |
| **5. Documentation & Publishing** | Uploaded source files (`AI-PROJECT/`), screenshot, and `README.md` to GitHub. | Live public repository at `nithishkumark874-29/smart-pdf-study-assistant-rag`. |
| **6. Project Showcase** | Published Task 1 showcase post on LinkedIn with repository link and app screenshot. | Completed Task 1 submission on Growfinix Portal. |

---

## 3. Challenges Faced & Solutions

1. **Preventing Hallucinations:**  
   - *Challenge:* Ensuring answers stay strictly faithful to uploaded PDF content.  
   - *Solution:* Passed only top-ranked retrieved chunks into the Gemini prompt and displayed expandable source citations beneath every response so users can verify the facts directly.
2. **Keeping Setup Lightweight:**  
   - *Challenge:* Avoiding complex local database installs for a student-friendly tool.  
   - *Solution:* Used **NumPy** for in-memory similarity search, making the app runnable with just `pip install streamlit pypdf numpy google-genai`.
3. **API Key Security:**  
   - *Challenge:* Avoiding hardcoding credentials in public GitHub code.  
   - *Solution:* Added a masked password input field in the Streamlit sidebar so each user enters their own Gemini API key at runtime.

---

## 4. Next Steps & Future Improvements

- Add support for larger multi-document libraries with persistent vector caching.
- Experiment with semantic chunk overlap tuning and hybrid keyword + vector retrieval.
- Add export options for chat Q&A summaries as study revision notes.
