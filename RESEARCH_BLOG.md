# Technical Blog & Research Article — Building a Lightweight RAG Study Assistant with Gemini, NumPy, and Streamlit

**Author:** Nithish Kumar K  
**Candidate ID (C.ID):** GFX-2026-2091  
**Domain:** Artificial Intelligence  
**Program:** Growfinix Internship Program  
**Repository:** https://github.com/nithishkumark874-29/smart-pdf-study-assistant-rag  

---

## Abstract

Large Language Models (LLMs) are powerful at answering general questions, yet they frequently struggle with domain-specific or document-specific queries due to context limits and hallucinations. **Retrieval-Augmented Generation (RAG)** bridges this gap by grounding LLM responses in verified source text retrieved at query time. In this article, I share the architecture, design trade-offs, and implementation takeaways behind the **Smart PDF Study Assistant (RAG)**—a lightweight, locally runnable web application built using **Python**, **Streamlit**, **pypdf**, **NumPy**, and **Google Gemini (`google-genai`)**.

---

## 1. Why Retrieval-Augmented Generation (RAG)?

When students or professionals study from dense PDF lecture notes, textbooks, or official documents, two common problems arise:
1. **Manual searching is slow:** Finding exact dates, definitions, or rules across dozens of pages interrupts focus.
2. **Un-grounded AI can hallucinate:** Standard chatbots may guess plausible-sounding answers that do not match the actual PDF.

RAG solves both issues by splitting the workflow into two clear stages:
- **Retrieval:** Find the exact passages inside the uploaded PDFs that match the user's question.
- **Generation:** Feed only those passages to the LLM and instruct it to answer strictly from that context while citing the source file and page number.

---

## 2. Architecture: Keeping RAG Lightweight

Many production RAG tutorials require setting up external vector databases (such as Pinecone, Chroma, or Milvus) before answering a single question. For a student-friendly study tool that needs to run easily on a personal laptop, I chose a minimal, zero-infrastructure architecture:

```
PDF Upload → Text Extraction (pypdf) → Chunking → In-Memory Similarity Search (NumPy) → Prompt Augmentation → Google Gemini (google-genai) → Grounded Answer + Page Citations (Streamlit UI)
```

### Design Choices
- **`pypdf` for Page-Preserving Extraction:** Extracting text page by page keeps exact filename and page number metadata attached to every chunk, making verifiable citations straightforward.
- **`numpy` for Fast In-Memory Retrieval:** Instead of running a separate database server, NumPy computes similarity scores directly in memory. This keeps installation down to a single command: `pip install streamlit pypdf numpy google-genai`.
- **`google-genai` (Google Gemini) for Grounded Generation:** The prompt explicitly constrains Gemini to answer using only the retrieved excerpts and to include citations.
- **`streamlit` for an Interactive UI:** A clean chat interface with a sidebar password field ensures users supply their own Gemini API key at runtime—no credentials are ever hardcoded in GitHub.

---

## 3. Verification & Real-World Testing

Running the app locally (`http://localhost:8503/`) with `NITHISH _OfferLetter.pdf` confirmed that multi-turn Q&A works accurately with expandable citation cards:

| Query | Grounded Response | Verified Source |
| :--- | :--- | :--- |
| *"What is my candidate ID and internship role?"* | `GFX-2026-2091` — **Artificial Intelligence** | `NITHISH _OfferLetter.pdf, Page 1` |
| *"What is the start date and duration mentioned in this letter?"* | Start date: `07/12/2026`, Duration: `1 month` | `NITHISH _OfferLetter.pdf, Page 1` |

Under every assistant reply, the **View Retrieved Source Citations** expander lets users inspect the exact quote from the PDF, turning the AI from a "black box" into a verifiable study partner.

---

## 4. Key Takeaways

1. **Citations build trust:** Showing the exact retrieved snippet alongside the answer makes it immediately obvious whether the model stayed faithful to the source.
2. **Start simple before scaling:** An in-memory NumPy index handles everyday lecture PDFs effortlessly without infrastructure overhead.
3. **Security matters even in small demos:** Masking runtime API keys in the sidebar protects credentials when pushing code to public GitHub repositories.

---

## 5. Future Scope

- Persistent disk caching for indexing larger multi-PDF course libraries.
- Hybrid keyword + vector scoring to improve recall on exact acronyms and formulas.
- One-click export of Q&A sessions into structured study revision notes.
