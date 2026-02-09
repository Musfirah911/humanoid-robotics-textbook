---
id: 1
title: Establish Project Constitution
stage: constitution
date: 2025-12-17
surface: agent
model: gemini-pro
feature: none
branch: master
user: Musfirah Tabassum
command: /sp.constitution
labels: [constitution, principles, setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
tests:
 - none
---

## Prompt

$ARGUMENTS

Project:
AI-Native Technical Book on Physical AI & Humanoid Robotics with Embedded RAG Chatbot

Core principles:
- Technical accuracy aligned with real robotics and AI systems
- AI-native, spec-driven authoring (Spec-Kit Plus + Claude Code)
- Clarity for CS, AI, and robotics learners
- Reproducibility and implementation-first explanations
- Systems thinking across AI, simulation, and infrastructure

Key standards:
- No hallucinated APIs or tools
- All concepts mapped to real technologies
- Clear separation of theory, architecture, and hands-on practice
- RAG responses grounded strictly in book content
- Selected-text Q&A must use only user-highlighted text

Tech stack:
- Book: Docusaurus, GitHub Pages
- Authoring: Spec-Kit Plus, Claude Code
- Chatbot: OpenAI Agents / ChatKit
- Backend: FastAPI
- DB: Neon Serverless Postgres
- Vector DB: Qdrant Cloud (Free Tier)

Content scope:
- Physical AI & Embodied Intelligence
- Modules:
  1. ROS 2 (nodes, topics, rclpy, URDF)
  2. Digital Twins (Gazebo, Unity, sensors)
  3. NVIDIA Isaac (Sim, Isaac ROS, Nav2)
  4. Vision-Language-Action (voice → plan → act)
- Capstone: Voice-driven autonomous humanoid

Constraints:
- Code must be runnable or clearly marked as pseudocode
- Simulations must follow real physics
- Consistent terminology across book and chatbot
- Zero plagiarism tolerance

Success criteria:
- Book deployed on GitHub Pages
- RAG chatbot answers accurately and context-correctly
- Selected-text Q&A enforced
- End-to-end humanoid workflow is clear and reproducible

## Response snapshot

I have updated the project constitution and aligned the plan template with the new principles. A prompt history record has been created to document this exchange.

## Outcome

- ✅ Impact: Established the foundational principles for the project, ensuring all future development aligns with the core goals.
- 🧪 Tests: none
- 📁 Files: 
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
- 🔁 Next prompts: none
- 🧠 Reflection: The constitution provides a solid framework for decision-making. Propagating the principles into the plan template will help enforce them.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
