# Research Plan: Module 2 - Digital Twin

This document outlines the key research tasks required to resolve open questions for the design of Module 2.

## Research Tasks

### 1. Chapter Ordering and Progression Logic
- **Question**: What is the most effective learning path for teaching robotics simulation?
- **Task**: Analyze established robotics curricula and tutorials. Compare two primary approaches: 
    1.  **ROS-First**: Start with Gazebo due to its tight integration with ROS 2, then introduce Unity for advanced visualization.
    2.  **Parallel Tracks**: Introduce simulation concepts abstractly, then present Gazebo and Unity as parallel implementation options.
- **Deliverable**: A proposed chapter outline with a clear rationale for the chosen progression.

### 2. Depth of Physics Theory vs. Applied Explanation
- **Question**: What is the minimum required physics knowledge for a learner to be effective?
- **Task**: Identify the target audience's likely background in physics. Determine the essential theoretical concepts (e.g., collision models, joint dynamics, inertia tensors) that must be explained, versus those that can be treated as configured parameters in a "black box."
- **Deliverable**: A short document defining the required level of theoretical depth and providing a list of key concepts to explain.

### 3. Separation of Gazebo and Unity Responsibilities
- **Question**: When should a learner choose Gazebo over Unity, and vice-versa?
- **Task**: Create a clear value proposition for each simulator within the context of humanoid robotics. Define which tool is better suited for specific tasks.
- **Deliverable**: A comparison table or checklist that clearly delineates the strengths and primary use cases for Gazebo (e.g., ROS-native prototyping, sensor modeling) and Unity (e.g., high-fidelity graphics, VR/AR interfaces, complex environment interaction).

### 4. Level of Sensor Simulation Detail
- **Question**: How realistically do we need to model sensors for educational purposes?
- **Task**: Identify the most critical sensors for humanoid robotics (IMU, cameras, LiDAR, force/torque sensors). Research how to model them in both Gazebo and Unity, including common plugins and configurations.
- **Deliverable**: A guideline for sensor simulation that balances realism with ease of use for the learner. It should specify the recommended level of abstraction for each sensor type.

### 5. Tradeoff between Conceptual Clarity and Technical Rigor
- **Question**: How do we maintain technical accuracy without overwhelming the learner?
- **Task**: Develop a brief style guide for explaining complex simulation topics.
- **Deliverable**: A document with 1-2 examples demonstrating how to explain a topic (e.g., the difference between a visual and collision mesh in URDF/SDF) in a way that is both technically precise and conceptually accessible.
