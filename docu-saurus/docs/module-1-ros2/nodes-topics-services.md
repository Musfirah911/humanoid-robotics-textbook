---
title: Nodes, Topics, & Services
sidebar_position: 2
---

# Nodes, Topics, and Services

In the previous chapter, we introduced ROS 2 as the nervous system of a robot. Now, let's dissect that nervous system and understand its fundamental components: nodes, topics, and services. These are the building blocks of any ROS 2 application.

## The Anatomy of a ROS 2 System

A ROS 2 system is a distributed network of processes called **nodes**. Each node is responsible for a specific task, such as controlling a motor, reading a sensor, or planning a path. These nodes communicate with each other by passing messages. The two primary communication methods are **topics** and **services**.

- **Nodes:** A node is the smallest unit of computation in ROS 2. Think of it as a small, dedicated program that performs a single function. For a humanoid robot, you might have a `camera_driver` node, a `leg_controller` node, an `object_detector` node, and a `path_planner` node. Each runs independently, making the system modular and fault-tolerant. If the `object_detector` node crashes, the `leg_controller` can still function.

- **Topics:** Topics are the primary mechanism for asynchronous, one-to-many communication. They are named buses over which nodes exchange messages. Nodes can **publish** messages to a topic or **subscribe** to a topic to receive messages. This publish-subscribe model is at the heart of ROS 2's decoupling power.

- **Services:** Services are used for synchronous, one-to-one communication. They are based on a request-reply model. One node (the **client**) sends a request to another node (the **server**), which processes the request and sends back a reply. This is useful for tasks that require a confirmation, such as "move arm to position X" or "get current robot pose."

## Topics vs. Services: When to Use What?

Choosing between topics and services depends on the nature of the communication you need.

### Use Topics for:

-   **Continuous data streams:** Sensor data (IMU, cameras, encoders), robot state, and control commands are perfect for topics. A sensor publishes data continuously, and multiple nodes may need to subscribe to it.
-   **Asynchronous communication:** When the sender doesn't need to wait for a response, topics are the way to go. The "fire and forget" nature of topics is efficient for many robotics tasks.
-   **One-to-many or many-to-many communication:** A single topic can have multiple publishers and multiple subscribers, making it ideal for broadcasting information.

**Humanoid Control Example (Topics):**

Consider a humanoid's balancing system.
-   An `imu_node` continuously publishes the robot's orientation (roll, pitch, yaw) to an `/imu/data` topic.
-   A `balance_controller` node subscribes to `/imu/data`. Based on the orientation, it calculates the necessary adjustments to the robot's joints.
-   It then publishes these adjustments as motor commands to topics like `/left_leg/joint_states` and `/right_leg/joint_states`.
-   The motor controller nodes for each leg subscribe to their respective topics and actuate the motors.

Here's a simple diagram:
```
[imu_node] --(/imu/data)--> [balance_controller] --(/left_leg/joint_states)--> [left_leg_motor_controller]
                                             |
                                             --(/right_leg/joint_states)--> [right_leg_motor_controller]
```

### Use Services for:

-   **Discrete actions:** When you need to trigger a specific action and know when it's done, use a service.
-   **Request-reply interactions:** If you need a result back from a node, a service is the natural choice.
-   **One-to-one communication:** While not a strict rule, services are typically a one-to-one interaction between a client and a server.

**Humanoid Control Example (Services):**

Imagine you want the humanoid to wave its hand.
-   A `gesture_control` node acts as a service client.
-   It calls a service named `/right_arm/move_to_position` provided by the `right_arm_controller` node.
-   The request might contain the target joint angles for the wave.
-   The `right_arm_controller` (the service server) receives the request, executes the arm movement, and when the movement is complete, it sends a reply (e.g., `success: true`).
-   The `gesture_control` node waits for this reply before proceeding.

Here's a simple diagram:
```
[gesture_control_client] --(request: target_position)--> [right_arm_controller_server]
                           <--(response: success)----------
```

## Messages: The Language of ROS

Nodes communicate by passing ROS **messages**. A message is a simple data structure, with typed fields. For example, a `Twist` message, often used for velocity commands, has two components: `linear` and `angular`, both of which are `Vector3` messages (with `x`, `y`, and `z` fields).

ROS provides a rich set of standard message types, but you can also define your own custom messages to suit your application's needs. For a service, you define two messages: one for the request and one for the response.

By understanding nodes, topics, and services, you now have the foundational knowledge to design and build complex ROS 2 applications. In the next chapter, we'll see how to bring these concepts to life using the Python client library, `rclpy`.