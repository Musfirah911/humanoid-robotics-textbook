# Data Model: Vision-Language-Action (VLA) Book Project

This document outlines the key entities and their relationships as described in the Vision-Language-Action (VLA) book project specification. These entities represent the core concepts and components that the book will detail.

## Key Entities

### 1. Autonomous Humanoid
*   **Description**: The robotic platform capable of perception (e.g., computer vision), cognitive planning, navigation, and manipulation. This is the central actor in the capstone project.
*   **Attributes**:
    *   `Capabilities`: Perception (object recognition), planning, navigation (obstacle avoidance), manipulation (grasping, moving objects).
    *   `Components`: Sensors (cameras, lidar), actuators, processing unit.
    *   `Interaction Modes`: Receives voice commands, executes physical actions.

### 2. Large Language Model (LLM)
*   **Description**: The AI component responsible for natural language understanding, cognitive planning, and translating high-level instructions into executable sequences of robotic actions.
*   **Attributes**:
    *   `Role`: Natural Language Understanding (NLU), task decomposition, sequence generation, common-sense reasoning.
    *   `Input`: Text from voice commands.
    *   `Output`: Structured plans or action sequences for the robot.

### 3. Voice Command
*   **Description**: Natural language input provided by a human user to instruct the autonomous humanoid.
*   **Attributes**:
    *   `Format`: Spoken language.
    *   `Content`: High-level instructions (e.g., "Clean the room," "Fetch the red block").
    *   `Processing Status`: Captured, transcribed, interpreted.

### 4. OpenAI Whisper
*   **Description**: The system used for converting spoken voice commands into written text.
*   **Attributes**:
    *   `Role`: Speech-to-Text (STT) transcription.
    *   `Input`: Audio stream of voice commands.
    *   `Output`: Text transcription of voice commands.

### 5. ROS 2 (Robot Operating System 2)
*   **Description**: The robotic operating system facilitating communication, coordination, and execution of actions among different robotic components and software modules.
*   **Attributes**:
    *   `Role`: Inter-process communication (nodes, topics, services), hardware abstraction, action execution.
    *   `Components`: Nodes (e.g., for navigation, manipulation, perception), topics (data streams), services (request/response).

### 6. Simulation Environment
*   **Description**: The virtual space where the humanoid operates and is tested, allowing for safe and reproducible experimentation.
*   **Attributes**:
    *   `Features`: Physics engine, realistic rendering, sensor simulation.
    *   `Purpose`: Testing algorithms, validating plans, demonstrating capabilities without physical hardware.

### 7. Object
*   **Description**: Physical items present in the environment that the humanoid interacts with (identifies, manipulates).
*   **Attributes**:
    *   `Properties`: Position, orientation, type (e.g., "red block"), grasp points.
    *   `Interaction`: Can be recognized, navigated to, grasped, moved.

### 8. Research Paper (Book)
*   **Description**: The final artifact documenting the VLA concepts, architecture, and the capstone project.
*   **Attributes**:
    *   `Content`: Introduction, background, technical explanations, capstone project details, evaluation, discussion, conclusion.
    *   `Format`: Markdown, APA-style citations, Docusaurus compatible.
    *   `Metadata`: Chapters, sections, figures, references.
