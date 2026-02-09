# Quickstart Guide: Module 2 - Digital Twin

This guide provides the necessary steps to set up your environment for the Digital Twin module.

## 1. Introduction

This module will guide you through the process of creating and controlling digital twins of humanoid robots using industry-standard simulators. You will learn how to use Gazebo and Unity, two powerful tools for robotics simulation, and integrate them with the ROS 2 ecosystem.

## 2. Prerequisites

- **Operating System**: Ubuntu 22.04 LTS is strongly recommended for the best compatibility with ROS 2 and Gazebo.
- **Module 1**: You should have a working knowledge of ROS 2, as covered in Module 1, including topics, nodes, and URDF.
- **Hardware**: A computer with a dedicated GPU (NVIDIA recommended) will significantly improve the performance of 3D simulation.

## 3. Software Installation

### a. ROS 2 Humble Hawksbill

If you do not have it installed from Module 1, follow the official documentation to install the "ROS 2 Desktop" version.

- **[Official ROS 2 Humble Installation Guide](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debians.html)**

After installation, ensure you have sourced your ROS 2 environment. You may want to add this to your `.bashrc` file:
```bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

### b. Gazebo Fortress

This module uses Gazebo Fortress, which integrates well with ROS 2 Humble. Install it and the ROS 2 integration plugins.

```bash
sudo apt-get update
sudo apt-get install gz-fortress
sudo apt-get install ros-humble-ros-gz
```

### c. Unity

Unity is used for high-fidelity simulation and advanced visualization.

1.  **Install Unity Hub**: Download and install the Unity Hub for Linux from the official Unity website.
    - **[Download Unity Hub](https://unity.com/download)**
2.  **Install Unity Editor**: Open the Unity Hub and navigate to the "Installs" tab. Install the latest **Unity 2022 LTS** version. Make sure to include "Linux Build Support (IL2CPP)" during installation.
3.  **ROS-Unity Integration**: The necessary Unity packages for ROS 2 integration will be specified and imported in the relevant chapters.

## 4. Environment Verification

Run these simple checks to ensure your environment is set up correctly.

### a. Check ROS 2

Run the ROS 2 `doctor` tool to check for any issues.
```bash
ros2 doctor
```
If all checks pass, your ROS 2 environment is ready.

### b. Check Gazebo

Launch a simple Gazebo world from the command line.
```bash
gz sim shapes.sdf
```
You should see a window appear with several geometric shapes.

### c. Check Unity

1.  Launch the Unity Hub.
2.  Go to the "Projects" tab and click "New project".
3.  Select the "3D Core" template, give it a name (e.g., "Unity-Check"), and click "Create project".
4.  If the Unity Editor opens successfully and shows an empty scene, your Unity installation is working correctly.
