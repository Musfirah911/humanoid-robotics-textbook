# Quickstart Guide

This guide provides instructions for setting up the development environment for both the Docusaurus-based book and the RAG chatbot backend.

## 1. Docusaurus Frontend (`docu-saurus/`)

The frontend is a standard Docusaurus project.

### Prerequisites

- [Node.js](https://nodejs.org/en/) (v18.0 or later)
- [npm](https://www.npmjs.com/)

### Installation

1.  Navigate to the Docusaurus project directory:
    ```bash
    cd docu-saurus
    ```

2.  Install the dependencies:
    ```bash
    npm install
    ```

### Running the Development Server

1.  From the `docu-saurus` directory, run the following command:
    ```bash
    npm run start
    ```

2.  The site will be available at `http://localhost:3000`.

## 2. RAG Backend (`rag-backend/`)

The backend is a Python application built with FastAPI.

### Prerequisites

- [Python](https://www.python.org/downloads/) (v3.11 or later)

### Installation

1.  Navigate to the backend project directory (you will need to create this directory first):
    ```bash
    # From the repository root
    mkdir rag-backend
    cd rag-backend
    ```

2.  Create a Python virtual environment:
    ```bash
    python -m venv venv
    ```

3.  Activate the virtual environment:
    - **Windows**: `venv\Scripts\activate`
    - **macOS/Linux**: `source venv/bin/activate`

4.  Create a `requirements.txt` file and add the following dependencies:
    ```txt
    fastapi
    uvicorn[standard]
    qdrant-client
    psycopg2-binary
    # Add other dependencies as needed
    ```

5.  Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Running the Development Server

1.  Create a `main.py` file in a `src` subdirectory.

2.  From the `rag-backend` directory, run the FastAPI application using Uvicorn:
    ```bash
    uvicorn src.main:app --reload
    ```

3.  The API will be available at `http://localhost:8000`, with interactive documentation at `http://localhost:8000/docs`.
