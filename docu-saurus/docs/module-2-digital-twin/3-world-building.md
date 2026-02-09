---
sidebar_position: 3
---

# Chapter 3: Environment and World Building

A digital twin is more than just a model of a robot; it's a model of the robot *in its environment*. A simulation is only as useful as the world it takes place in. In this chapter, we'll explore how to create rich, interactive worlds in Gazebo that provide a meaningful testbed for our humanoid robots.

Gazebo worlds are defined using the **Simulation Description Format (SDF)**. An SDF file is an XML-based format that describes everything in a simulation scene: the robots, the lights, the physics, and all the environmental objects.

## Terrain and Object Modeling

The foundation of any world is its physical layout. This includes the ground, buildings, furniture, and any other objects the robot might interact with.

### Simple Shapes

The easiest way to build a world is by using primitive geometric shapes. SDF allows you to define simple objects like boxes, spheres, and cylinders. You can combine these to create more complex structures. For each shape, you define its size, position, and physical properties (mass, friction, etc.). This is perfect for creating simple test environments like obstacle courses or flat planes.

### 3D Meshes

For more realistic environments, you can import 3D models created in external software like Blender or SolidWorks. Gazebo supports common mesh formats like COLLADA (`.dae`) and STL (`.stl`). When using meshes, it's important to remember the distinction between `visual` and `collision` geometries:

-   **Visual Mesh**: This is the high-polygon, detailed model that you see rendered in the simulator. It can have complex shapes and textures to make the world look realistic.
-   **Collision Mesh**: This is a simplified, low-polygon version of the model that the physics engine uses for collision detection. Using a simplified shape (like a convex hull of the visual model) dramatically speeds up the simulation without sacrificing much physical accuracy.

For terrain, you can use a **heightmap**, which is a grayscale image where the brightness of each pixel corresponds to the elevation of the terrain at that point. This is an efficient way to create large, non-flat landscapes.

## Static vs. Dynamic Elements

Objects in your simulation world can be classified as either static or dynamic. The distinction is crucial for both realism and performance.

-   **Static Elements**: These are objects that are part of the world and do not move. Examples include the ground, walls, and large, heavy furniture. By marking an object as `static` in the SDF file (`<static>true</static>`), you are giving the physics engine a major optimization. The engine knows that it does not need to solve for the forces or motion of these objects, which significantly reduces the computational load. A static object has infinite mass and will not move, no matter what force is applied to it.

-   **Dynamic Elements**: These are objects that are affected by physics and can move. Examples include a ball the robot needs to pick up, a door it needs to open, or a chair that can be knocked over. These objects have defined mass and inertial properties, and the physics engine will calculate their motion in every step of the simulation loop.

A well-designed world uses static objects wherever possible to ensure the simulation runs efficiently. Only objects that the robot is intended to manipulate or move should be made dynamic.

## Integrating Robot Models

The final step in world building is to add your robot. While you can define a robot directly within the world's SDF file, the best practice is to keep the robot's model separate and include it in the world.

Gazebo uses the same SDF format to define robot models. However, the ROS ecosystem primarily uses the **Unified Robot Description Format (URDF)**. URDF is an XML format focused on describing the kinematics and dynamics of a single robot. It defines the robot's links, joints, sensors, and visual appearance.

So how do we use a URDF model in an SDF world?

1.  **The `<include>` Tag**: The SDF format provides an `<include>` tag that allows you to insert another SDF file into your world.
2.  **URDF to SDF Conversion**: When you "spawn" a URDF model into a running Gazebo simulation (a common workflow in ROS), Gazebo internally converts the URDF file into an SDF model. This conversion works well for the basic structure of the robot but sometimes loses more complex information.
3.  **SDF is a Superset**: A key fact to remember is that SDF is a superset of URDF. Anything that can be defined in URDF can also be defined in SDF. SDF includes many features that URDF lacks, such as the ability to model lights, entire worlds, and more advanced physics properties.

For this reason, while URDF is excellent for defining the robot's structure in a way that is compatible with many different ROS tools (like RViz and MoveIt), it's often beneficial to have a dedicated, feature-rich SDF model of your robot for use specifically within Gazebo. This allows you to take full advantage of Gazebo's capabilities. In practice, many robotics projects maintain both a URDF and a more detailed SDF version of their robot.