# Data Model

This document defines the data structures for the RAG (Retrieval-Augmented Generation) chatbot backend.

## 1. DocumentChunk

Represents a piece of text content from the book that has been indexed for retrieval.

**Fields**:

| Name | Type | Description |
| :--- | :--- | :--- |
| `id` | `UUID` | Primary Key. A unique identifier for the chunk. |
| `content`| `TEXT` | The raw text content of the chunk. |
| `source_chapter` | `VARCHAR`| The chapter from which the chunk was extracted (e.g., "Chapter 1: ROS 2 Overview"). |
| `source_section` | `VARCHAR`| The section within the chapter (e.g., "Nodes, Topics, Services"). |
| `embedding` | `VECTOR` | The vector embedding of the `content`, used for similarity searches. Stored in Qdrant. |

## 2. ChatMessage

Represents a single message within a conversation session.

**Fields**:

| Name | Type | Description |
| :--- | :--- | :--- |
| `id` | `UUID` | Primary Key. A unique identifier for the message. |
| `session_id` | `UUID` | Foreign Key. Groups messages belonging to the same user conversation. |
| `role` | `ENUM` | The author of the message. Can be `'user'` or `'bot'`. |
| `content` | `TEXT` | The textual content of the message. |
| `timestamp`| `TIMESTAMP`| The time the message was created. |
| `sources` | `JSONB` | For messages where `role` is `'bot'`, this field stores an array of `DocumentChunk` IDs that were used as context to generate the response. |

## Relationships

- A `ChatMessage` with `role = 'bot'` may be associated with multiple `DocumentChunk`s via its `sources` field.
- The `session_id` in `ChatMessage` links multiple messages together to form a single conversation history.

## Storage

- **`DocumentChunk` embeddings** will be stored and indexed in **Qdrant**.
- **`ChatMessage` history** and `DocumentChunk` metadata (everything except the embedding) will be stored in **Neon Serverless Postgres**.
