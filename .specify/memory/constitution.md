<!--
Sync Impact Report:
- Version change: 0.0.0 → 1.0.0
- List of modified principles:
  - PRINCIPLE_1_NAME → I. Technical Accuracy
  - PRINCIPLE_2_NAME → II. AI-Native Authoring
  - PRINCIPLE_3_NAME → III. Learner-Centric Clarity
  - PRINCIPLE_4_NAME → IV. Reproducibility
  - PRINCIPLE_5_NAME → V. Systems Thinking
  - PRINCIPLE_6_NAME → VI. Grounded RAG
- Added sections:
  - Technology Stack
  - Content Scope
- Removed sections: None
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
  - ✅ .specify/templates/spec-template.md
  - ✅ .specify/templates/tasks-template.md
- Follow-up TODOs: None
-->
# AI-Native Technical Book on Physical AI & Humanoid Robotics Constitution

## Core Principles

### I. Technical Accuracy
Aligned with real robotics and AI systems. No hallucinated APIs or tools. All concepts mapped to real technologies.

### II. AI-Native Authoring
Spec-driven authoring using Spec-Kit Plus and Claude Code.

### III. Learner-Centric Clarity
Content must be clear for Computer Science, AI, and robotics learners. Clear separation of theory, architecture, and hands-on practice.

### IV. Reproducibility
Implementation-first explanations. Code must be runnable or clearly marked as pseudocode. Simulations must follow real physics.

### V. Systems Thinking
Emphasize connections across AI, simulation, and infrastructure.

### VI. Grounded RAG
RAG responses must be strictly grounded in the book's content. Selected-text Q&A must use only user-highlighted text.

## Technology Stack
- Book: Docusaurus, GitHub Pages
- Authoring: Spec-Kit Plus, Claude Code
- Chatbot: OpenAI Agents / ChatKit
- Backend: FastAPI
- DB: Neon Serverless Postgres
- Vector DB: Qdrant Cloud (Free Tier)

## Content Scope
- Physical AI & Embodied Intelligence
- Modules:
  1. ROS 2 (nodes, topics, rclpy, URDF)
  2. Digital Twins (Gazebo, Unity, sensors)
  3. NVIDIA Isaac (Sim, Isaac ROS, Nav2)
  4. Vision-Language-Action (voice → plan → act)
- Capstone: Voice-driven autonomous humanoid

## Governance
- Consistent terminology across book and chatbot.
- Zero plagiarism tolerance.
- Book deployed on GitHub Pages.
- RAG chatbot answers accurately and context-correctly.
- Selected-text Q&A enforced.
- End-to-end humanoid workflow is clear and reproducible.

**Version**: 1.0.0 | **Ratified**: 2025-12-17 | **Last Amended**: 2025-12-17