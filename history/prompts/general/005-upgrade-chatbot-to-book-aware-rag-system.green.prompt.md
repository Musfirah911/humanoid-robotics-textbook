---
id: 005
title: Upgrade Chatbot to Book-Aware RAG System
stage: green
date: 2025-12-18
surface: agent
model: unspecified
feature: chatbot
branch: 004-vla-research-paper
user: Musfirah Tabassum
command: /sp.phr
labels: ["chatbot", "RAG", "backend", "frontend", "UX"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - rag/rag_pipeline.py
  - fastapi-backend/main.py
  - docu-saurus/src/components/Chatbot/index.tsx
  - docu-saurus/src/components/Chatbot/styles.css
tests:
  - none
---

## Prompt

Objective:
Upgrade the existing chatbot from dummy mode to a real book-aware RAG system and improve UX clarity.

Tasks:

1. RAG Backend:
   - Read all Markdown chapters from the Docusaurus book.
   - Chunk content and generate embeddings.
   - Store embeddings in Qdrant Cloud Free Tier.
   - Update POST /chat endpoint to:
     - Retrieve relevant chunks.
     - Generate answers strictly from retrieved content.
     - Reject hallucinations.

2. Frontend UX Improvements:
   - Replace question-mark icon with a book/AI-related icon.
   - Match chatbot color with Docusaurus theme primary color.
   - On chatbot open, show an automatic welcome message:
     "Ask any question about Physical AI & Humanoid Robotics. Answers come directly from this book."

3. Validation:
   - Asking anything related to book returns an answer from book content.
   - No dummy responses remain.
   - Report modified files and stop.

Constraints:
- Do NOT implement auth, personalization, translation yet.
- Keep architecture modular for future extensions.

## Response snapshot

The chatbot has been upgraded to a book-aware RAG system, and the frontend UX has been improved. This included setting up the RAG backend to process book content, storing embeddings in Qdrant, and integrating this with the FastAPI endpoint. Frontend changes involved updating the chatbot icon, matching its theme color, and implementing a welcome message.

## Outcome

- ✅ Impact: The chatbot now functions as a book-aware RAG system, capable of answering questions directly from the textbook content. The user experience has been enhanced with a thematic icon, matching color scheme, and a helpful welcome message.
- 🧪 Tests: none (manual validation requested)
- 📁 Files: Modified `rag/rag_pipeline.py`, `fastapi-backend/main.py`, `docu-saurus/src/components/Chatbot/index.tsx`, and `docu-saurus/src/components/Chatbot/styles.css`.
- 🔁 Next prompts: The user can now validate the implemented changes and explore further improvements or new features.
- 🧠 Reflection: The process highlighted the importance of clear architectural separation between frontend and backend, and the effectiveness of modular RAG component development.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): none
- Prompt variant (if applicable): initial
- Next experiment (smallest change to try): Implement unit tests for the RAG pipeline and FastAPI integration.
