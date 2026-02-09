---
title: Hands-On Examples
sidebar_position: 5
---

# Hands-On Project: Agent-Controlled Simulated Arm

In this chapter, we will bring together all the concepts we've learned: nodes, topics, services, and URDFs. We will create a simple, end-to-end project where a Python "agent" node controls a simulated robotic arm.

**The goal:** To have an agent node send a command to a simulated arm to move to a specific joint angle.

This project will involve:
1.  A URDF file for a simple one-joint arm.
2.  A simulator to visualize the arm and publish its state.
3.  A controller node that subscribes to commands and moves the arm.
4.  An agent node that publishes the desired joint angle.

## 1. The URDF: `simple_arm.urdf`

First, let's create the URDF for a simple arm with one revolute joint.

```xml
<!-- simple_arm.urdf -->
<robot name="simple_arm">
  <link name="base_link">
    <visual>
      <geometry>
        <cylinder length="0.2" radius="0.1"/>
      </geometry>
      <material name="grey">
        <color rgba="0.5 0.5 0.5 1"/>
      </material>
    </visual>
  </link>

  <link name="arm_link">
    <visual>
      <geometry>
        <box size="0.5 0.1 0.1"/>
      </geometry>
      <origin xyz="0.25 0 0" rpy="0 0 0"/>
      <material name="orange">
        <color rgba="1.0 0.5 0.0 1"/>
      </material>
    </visual>
  </link>

  <joint name="arm_joint" type="revolute">
    <parent link="base_link"/>
    <child link="arm_link"/>
    <origin xyz="0 0 0.1" rpy="0 0 0"/>
    <axis xyz="0 1 0"/>
    <limit lower="-1.57" upper="1.57" effort="10" velocity="1"/>
  </joint>
</robot>
```

Save this file as `simple_arm.urdf`.

## 2. The Simulator: RViz and `joint_state_publisher`

ROS provides tools to visualize a URDF file without needing a full-blown physics simulator like Gazebo. We will use **RViz**, the standard ROS visualization tool, and `joint_state_publisher`, a tool that provides a GUI to move the joints of a URDF.

Create a ROS 2 launch file to start everything up. A launch file is a script that can start and configure multiple nodes at once.

```python
# display_arm.launch.py
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
import xacro

def generate_launch_description():
    # Get the path to the URDF file
    urdf_file = os.path.join(
        get_package_share_directory('your_package_name'), # Replace with your package name
        'urdf',
        'simple_arm.urdf')

    # Process the URDF file
    robot_description_raw = xacro.process_file(urdf_file).toxml()

    return LaunchDescription([
        # Node to publish the robot model
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_description_raw}]
        ),
        # Node to provide a GUI to control the joints
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui',
            output='screen'
        ),
        # Node to start RViz with a config file
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            # arguments=['-d', '/path/to/your/rviz/config.rviz'] # Optional
        ),
    ])
```
*Note: This launch file assumes a package structure. For a quick test, you can run the nodes manually.*

If you run this launch file, RViz will open, and you should see the arm. The `joint_state_publisher_gui` window will have a slider that you can move to change the joint angle of the arm.

## 3. The Controller Node (Conceptual)

In a real robot, a controller node would subscribe to a command topic and actuate the motor. For this simulation, the `joint_state_publisher` is essentially our controller. It reads the `/joint_states` topic and updates the robot's pose. Our agent will publish to this topic.

## 4. The Agent Node

Now, let's create our agent node that publishes a desired joint angle. We will publish a `JointState` message to the `/joint_states` topic.

```python
# agent_node.py
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import math

class AgentNode(Node):
    def __init__(self):
        super().__init__('agent_node')
        self.publisher_ = self.create_publisher(JointState, 'joint_states', 10)
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.angle = 0.0

    def timer_callback(self):
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = ['arm_joint']
        msg.position = [self.angle]
        
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing joint angle: {self.angle:.2f}')
        
        # Simple logic to move the arm back and forth
        self.angle += 0.1
        if self.angle > 1.57:
            self.angle = -1.57

def main(args=None):
    rclpy.init(args=args)
    agent_node = AgentNode()
    rclpy.spin(agent_node)
    agent_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Running the Full Project

1.  Make sure you have a ROS 2 package set up.
2.  Save the URDF, launch file, and Python script in the appropriate directories.
3.  Build your package (`colcon build`).
4.  Source your setup files (`source install/setup.bash`).
5.  In one terminal, run the launch file: `ros2 launch your_package_name display_arm.launch.py`. This will start RViz and the robot state publisher.
6.  In another terminal, run the agent node: `ros2 run your_package_name agent_node`.

You should now see the arm in RViz moving back and forth as the agent node publishes new joint angles!

## Common Pitfalls and Debugging

-   **"No transform from [x] to [y]" error in RViz:** This usually means your `robot_state_publisher` is not running or not getting the correct URDF. Use `ros2 node list` and `ros2 topic list` to check. Make sure the `robot_description` topic has data.
-   **The robot doesn't move:**
    -   Check that your agent node is publishing to the correct topic (`/joint_states`). Use `ros2 topic echo /joint_states` to see the messages.
    -   Ensure the `name` field in your `JointState` message matches the joint name in your URDF (`arm_joint`).
-   **URDF parsing errors:** Check your URDF for valid XML syntax. Tools like `check_urdf` can help.

This simple project demonstrates the complete end-to-end workflow from a high-level agent to a simulated robot. By expanding on these principles, you can build complex behaviors for sophisticated humanoid robots. This concludes Module 1. You now have the foundational knowledge of ROS 2 to move on to more advanced topics.