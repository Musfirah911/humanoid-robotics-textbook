---
title: URDF for Humanoids
sidebar_position: 4
---

# Modeling Humanoids with URDF

So far, we have discussed the "nervous system" of our robot. Now, let's talk about its "body." In ROS, the physical structure of a robot is described using the Unified Robot Description Format (URDF). URDF is an XML format that allows you to model the kinematics and dynamics of your robot, as well as its visual appearance.

## The Structure of a URDF File

A URDF file describes a robot as a tree of **links** connected by **joints**.

-   **Links:** A link represents a rigid part of the robot, such as a limb, a sensor, or a chassis. Each link has its own coordinate frame. Links can have the following properties:
    -   **`<visual>`:** Describes the visual appearance of the link (e.g., its shape, color, and texture). This is what you see in simulation tools like RViz and Gazebo. You can use simple geometric shapes (box, cylinder, sphere) or import 3D mesh files (e.g., `.stl` or `.dae`).
    -   **`<collision>`:** Defines the collision geometry of the link. This is used by physics engines to calculate collisions. It is often a simplified version of the visual geometry for performance reasons.
    -   **`<inertial>`:** Specifies the inertial properties of the link (mass, center of mass, and inertia tensor). This is crucial for accurate physics simulation.

-   **Joints:** A joint connects two links and defines their relative motion. Each joint has a parent link and a child link. Joints can have the following types:
    -   **`revolute`:** A hinge joint that rotates around a single axis (e.g., an elbow or knee). It has defined upper and lower angle limits.
    -   **`continuous`:** A revolute joint with no angle limits (e.g., a wheel).
    -   **`prismatic`:** A sliding joint that moves along a single axis. It has defined upper and lower position limits.
    -   **`fixed`:** A rigid connection between two links. This is useful for attaching sensors or other components that don't move relative to the link they are attached to.
    -   **`floating`:** Allows motion in all 6 degrees of freedom.
    -   **`planar`:** Allows motion in a 2D plane.

## A Simple Two-Link Arm Example

Let's look at a simple URDF for a two-link arm.

```xml
<!-- simple_arm.urdf -->
<robot name="simple_arm">

  <!-- Base Link -->
  <link name="base_link">
    <visual>
      <geometry>
        <cylinder length="0.2" radius="0.1"/>
      </geometry>
    </visual>
  </link>

  <!-- Arm Link 1 -->
  <link name="arm_link_1">
    <visual>
      <geometry>
        <box size="0.5 0.1 0.1"/>
      </geometry>
      <origin xyz="0.25 0 0" rpy="0 0 0"/>
    </visual>
  </link>

  <!-- Joint 1: Connects base_link to arm_link_1 -->
  <joint name="joint1" type="revolute">
    <parent link="base_link"/>
    <child link="arm_link_1"/>
    <origin xyz="0 0 0.1" rpy="0 0 0"/>
    <axis xyz="0 1 0"/>
    <limit lower="-1.57" upper="1.57" effort="10" velocity="1"/>
  </joint>

  <!-- ... (arm_link_2 and joint2 would follow) ... -->

</robot>
```

In this example:
- We define a `base_link` and an `arm_link_1`.
- We define `joint1`, a revolute joint that connects `base_link` (the parent) to `arm_link_1` (the child).
- The `<origin>` tag within the joint specifies the pose of the child link's origin relative to the parent link's origin.
- The `<axis>` tag specifies the axis of rotation for the revolute joint.
- The `<limit>` tag defines the joint's limits.

## Humanoid Modeling Best Practices

Modeling a full humanoid robot is a complex task, but here are some best practices:

1.  **Start with a Base Link:** Every robot model needs a root link that is the base of the kinematic tree. For a humanoid, this is often a `base_link` located at the center of the pelvis.

2.  **Use a Consistent Coordinate System:** A common convention is to have the X-axis point forward, the Y-axis point left, and the Z-axis point up. Sticking to a convention makes a world of difference when debugging.

3.  **Separate Visual and Collision Models:** For complex shapes like a humanoid's torso or head, use detailed meshes for the `<visual>` element and simpler, convex shapes (or a combination of simple shapes) for the `<collision>` element. This significantly improves performance in physics simulations.

4.  **Accurate Inertial Properties:** Getting the `<inertial>` properties right is critical for realistic simulation, especially for dynamic tasks like walking and balancing. If you have a CAD model of your robot, your CAD software can often calculate these for you. If not, you may need to estimate them.

5.  **Use Xacro:** URDF files can get very long and repetitive. **Xacro** (XML Macros) is a macro language that helps you create more compact and readable URDFs. You can define constants, create macros for common link/joint patterns, and include other files. It is highly recommended for any non-trivial robot model.

    ```xml
    <!-- A simple Xacro macro -->
    <xacro:macro name="default_inertial" params="mass">
      <inertial>
        <mass value="${mass}" />
        <inertia ixx="1.0" ixy="0.0" ixz="0.0"
                 iyy="1.0" iyz="0.0"
                 izz="1.0" />
      </inertial>
    </xacro:macro>

    <link name="my_link">
      <xacro:default_inertial mass="10"/>
      ...
    </link>
    ```

6.  **Add Sensors:** You can model sensors like cameras, IMUs, and LiDARs by creating links for them and connecting them to the robot's body with fixed joints. ROS has standard plugins that can then be used to simulate these sensors in Gazebo.

A well-defined URDF is the foundation for almost everything you will do with your robot in ROS, from visualization and simulation to motion planning and control. In the next chapter, we will bring everything together in a hands-on project.