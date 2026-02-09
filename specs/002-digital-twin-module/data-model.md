# Data Model: Educational Content

This document defines the conceptual entities used to structure the educational content for the textbook modules.

## Core Entities

### Entity: Module
- **Description**: A top-level learning unit in the textbook, representing a major subject area.
- **Example**: "Module 2: The Digital Twin".
- **Attributes**:
    - `title`: The name of the module.
    - `description`: A brief summary of the module's content and goals.

### Entity: Chapter
- **Description**: A primary division within a Module, focusing on a specific topic.
- **Example**: "Introduction to Simulation", "Building a Humanoid in Gazebo".
- **Attributes**:
    - `title`: The name of the chapter.
    - `learning_objectives`: A list of skills or knowledge the learner will acquire.
- **Relationships**:
    - Belongs to one `Module`.
    - Contains one or more `Sections`.

### Entity: Section
- **Description**: A specific, manageable sub-topic within a Chapter. This is the primary unit of content delivery.
- **Example**: "Configuring Physics Properties", "Adding a LiDAR Sensor".
- **Attributes**:
    - `title`: The name of the section.
    - `content`: The main explanatory text (Markdown format).
- **Relationships**:
    - Belongs to one `Chapter`.
    - Contains zero or more `Code Examples`, `Diagrams`, and `Concepts`.

### Entity: Concept
- **Description**: An important term, keyword, or idea that is explained within a section.
- **Example**: "SDF (Simulation Description Format)", "Collision Mesh", "Inertia".
- **Attributes**:
    - `term`: The name of the concept.
    - `definition`: A clear and concise explanation.
- **Relationships**:
    - Embedded within one or more `Sections`.
    - May be linked to a central glossary.

### Entity: Code Example
- **Description**: A block of code used to demonstrate a practical application of a concept.
- **Attributes**:
    - `language`: The programming language (e.g., Python, XML, C++).
    - `code`: The code content itself.
    - `explanation`: Text describing what the code does.
- **Relationships**:
    - Belongs to one `Section`.

### Entity: Diagram
- **Description**: A visual aid to help explain a concept or system architecture.
- **Attributes**:
    - `image_url`: Path to the image file.
    - `caption`: A brief description of what the diagram illustrates.
- **Relationships**:
    - Belongs to one `Section`.
