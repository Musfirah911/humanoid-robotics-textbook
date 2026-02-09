# Tasks: Module 1 with RAG Chatbot

**Input**: Design documents from `specs/001-ros2-nervous-system/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

## Phase 1: Setup (Backend Project)

**Purpose**: Initialize the Python backend project for the RAG chatbot.

- [ ] T001 Create the backend directory structure in `rag-backend/` including `src/`, `src/api`, `src/core`, `src/services`, and `tests/`.
- [ ] T002 Initialize a Python virtual environment in `rag-backend/venv`.
- [ ] T003 Create `rag-backend/requirements.txt` with dependencies: `fastapi`, `uvicorn[standard]`, `qdrant-client`, `psycopg2-binary`, `python-dotenv`.
- [ ] T004 [P] Install Python dependencies from `rag-backend/requirements.txt`.
- [ ] T005 Create the main application file `rag-backend/src/main.py` with a health check endpoint (`/health`).

---

## Phase 2: Foundational (RAG Core Infrastructure)

**Purpose**: Build the core components of the RAG pipeline that are prerequisites for the chatbot functionality.

**⚠️ CRITICAL**: No chatbot work can begin until this phase is complete.

- [ ] T006 Implement the Qdrant connection service in `rag-backend/src/services/qdrant_service.py`.
- [ ] T007 Implement the Postgres connection service in `rag-backend/src/services/db_service.py` for chat history.
- [ ] T008 [P] Implement the core RAG pipeline logic in `rag-backend/src/core/rag_pipeline.py`, responsible for querying Qdrant and generating a response.
- [ ] T009 Create a content ingestion script in `rag-backend/scripts/ingest.py` to read Markdown from `docu-saurus/docs/`, chunk it, and store in Qdrant and Postgres.

**Checkpoint**: Foundation ready. RAG pipeline can be tested via a script.

---

## Phase 3: User Story 1 - Understand ROS 2 Fundamentals (Priority: P1) 🎯 MVP

**Goal**: Deliver the core educational content of Module 1.

**Independent Test**: Navigate to the Docusaurus site and verify that the new chapters for Module 1 are present, correctly formatted, and readable.

### Implementation for User Story 1

- [x] T010 [US1] Create the chapter file for the ROS 2 overview at `docu-saurus/docs/module1/ros-2-overview.md`.
- [x] T011 [P] [US1] Create the chapter file for nodes and topics at `docu-saurus/docs/module1/nodes-topics-services.md`.
- [x] T012 [P] [US1] Create the chapter file for rclpy agents at `docu-saurus/docs/module1/python-agents-rclpy.md`.
- [x] T013 [P] [US1] Create the chapter file for URDF at `docu-saurus/docs/module1/urdf-for-humanoids.md`.
- [x] T014 [US1] Write the content for the "ROS 2 Overview" chapter in `docu-saurus/docs/module1/ros-2-overview.md`.
- [x] T015 [P] [US1] Write the content for the "Nodes, Topics, Services" chapter in `docu-saurus/docs/module1/nodes-topics-services.md`.
- [x] T016 [US1] Update the Docusaurus sidebar configuration in `docu-saurus/sidebars.ts` to include the new Module 1 chapters.

**Checkpoint**: At this point, the core content of Module 1 should be visible and readable on the Docusaurus website.

---

## Phase 4: User Story 2 - Integrate Python Agents (Interactive Chatbot) (Priority: P2)

**Goal**: Allow users to ask questions about the book content via an interactive RAG chatbot.

**Independent Test**: Open the Docusaurus site, click the chat button, ask a question related to Module 1, and receive a relevant, grounded answer.

### Implementation for User Story 2

- [ ] T017 [US2] Implement the `/chat` API endpoint in `rag-backend/src/api/chat.py` that uses the RAG pipeline.
- [ ] T018 [P] [US2] Create the React component for the chatbot UI in `docu-saurus/src/components/Chatbot/index.tsx`.
- [ ] T019 [US2] Integrate the `Chatbot` component into the Docusaurus root layout (`docu-saurus/src/theme/Root.tsx`) to make it globally available.
- [ ] T020 [US2] Implement the frontend state management and API call logic within the `Chatbot` component.

**Checkpoint**: The chatbot is now functional and integrated into the Docusaurus frontend.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements, documentation, and deployment preparation.

- [ ] T021 [P] Review all written content against the `sp.constitution` for technical accuracy and clarity.
- [ ] T022 Create a `Dockerfile` in `rag-backend/Dockerfile` to containerize the FastAPI application.
- [ ] T023 Configure a GitHub Actions workflow in `.github/workflows/deploy.yml` to build and deploy the Docusaurus site to GitHub Pages.
- [ ] T024 Write deployment instructions for the RAG backend in `rag-backend/DEPLOY.md`.
- [ ] T025 Run the content ingestion script (`rag-backend/scripts/ingest.py`) to populate the RAG database.

---

## Dependencies & Execution Order

- **Setup (Phase 1)** -> **Foundational (Phase 2)**
- **Foundational (Phase 2)** -> **User Story 1 (Phase 3)**
- **Foundational (Phase 2)** -> **User Story 2 (Phase 4)**
- **User Story 1 & 2** -> **Polish (Phase 5)**

User Story 1 (content) and User Story 2 (chatbot) can be developed in parallel after the Foundational phase is complete.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 & 2.
2. Complete all tasks in Phase 3 (User Story 1).
3. **STOP and VALIDATE**: The core book content for Module 1 is live and readable. This is a valuable deliverable on its own.

### Incremental Delivery

1. Deliver the MVP (book content).
2. Complete Phase 4 (User Story 2) to add the interactive chatbot functionality as a feature enhancement.
3. Complete Phase 5 to deploy and finalize the project.
