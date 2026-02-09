---
title: Python Agents with rclpy
sidebar_position: 3
---

# Python Agents with rclpy

Now that we understand the core concepts of ROS 2, let's explore how to implement them in code. `rclpy` is the official Python client library for ROS 2. It provides a Pythonic interface to all of ROS 2's features, making it an excellent choice for rapid prototyping and high-level application development, such as bridging AI agents to robotic controllers.

## The rclpy Architecture

`rclpy` is a Python wrapper around the ROS 2 C client library (`rcl`). This architecture provides the best of both worlds: the performance of a low-level C implementation and the ease-of-use of a high-level Python API. When you create a publisher or subscriber in `rclpy`, you are interacting with a Python object that manages the underlying ROS 2 entities.

The basic workflow for a `rclpy` application is as follows:

1.  **Initialize `rclpy`:** `rclpy.init()`
2.  **Create a Node:** `node = rclpy.create_node('my_node')`
3.  **Create Publishers, Subscribers, Servers, or Clients:** `publisher = node.create_publisher(...)`
4.  **Do work:** Publish messages, process callbacks, etc.
5.  **Spin:** `rclpy.spin(node)` - This is the main event loop that processes all incoming messages and service requests.
6.  **Shutdown:** `node.destroy_node()` and `rclpy.shutdown()`

## A Minimal Publisher Example

Let's create a simple node that publishes a "Hello, World!" message to a topic.

```python
# simple_publisher.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SimplePublisher(Node):
    def __init__(self):
        super().__init__('simple_publisher')
        self.publisher_ = self.create_publisher(String, 'chatter', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello, World! {self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    simple_publisher = SimplePublisher()
    rclpy.spin(simple_publisher)
    simple_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

In this example:
- We create a class `SimplePublisher` that inherits from `Node`.
- In the constructor, we create a publisher for messages of type `String` on the topic `chatter`. The `10` is the queue size.
- We create a timer that calls `timer_callback` every 0.5 seconds.
- In `timer_callback`, we create a `String` message, populate its `data` field, and publish it.
- The `main` function initializes `rclpy`, creates an instance of our node, and enters the `spin` loop.

## A Minimal Subscriber Example

Now, let's create a node to listen to the messages from our publisher.

```python
# simple_subscriber.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SimpleSubscriber(Node):
    def __init__(self):
        super().__init__('simple_subscriber')
        self.subscription = self.create_subscription(
            String,
            'chatter',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    simple_subscriber = SimpleSubscriber()
    rclpy.spin(simple_subscriber)
    simple_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

In this example:
- We create a `SimpleSubscriber` node.
- We create a subscription to the `chatter` topic.
- We provide `listener_callback` as the function to be called whenever a new message is received.
- The `listener_callback` function simply logs the received message.

To run these examples, save them as `simple_publisher.py` and `simple_subscriber.py`, and run each in a separate terminal after sourcing your ROS 2 environment. You will see the publisher sending messages and the subscriber receiving them.

## Bridging AI Agents to ROS 2 Controllers

The real power of `rclpy` in the context of humanoid robotics is its ability to serve as a bridge between high-level AI and low-level control. An AI agent, perhaps running a large language model or a sophisticated planning algorithm, can be encapsulated in a ROS 2 node. This "agent node" can then communicate with the rest of the robot's systems using standard ROS 2 mechanisms.

For example, an AI agent might decide that the robot should "pick up the red ball." The agent node would translate this high-level command into a series of ROS 2 messages and service calls:

1.  **Service Call:** The agent node calls a `/vision/detect_object` service with the request `"object": "red ball"`. The vision system processes this, finds the ball, and returns its coordinates in the response.
2.  **Service Call:** The agent node calls a `/path_planner/plan_to_target` service with the ball's coordinates. The path planner computes a trajectory for the arm and returns it.
3.  **Publish Messages:** The agent node publishes the arm trajectory to the `/arm_controller/joint_trajectory` topic. The arm controller subscribes to this topic and executes the movement.

This architecture allows for a clean separation of concerns. The AI agent doesn't need to know about the specifics of motor control, and the motor controller doesn't need to know about the high-level goal. They just need to agree on the ROS 2 interface between them.

```python
# a_simple_ai_agent_node.py
# ... (imports and node setup)
# This is a conceptual example
class AIAgentNode(Node):
    def __init__(self):
        super().__init__('ai_agent_node')
        # Create a client for the vision service
        self.vision_client = self.create_client(DetectObject, '/vision/detect_object')
        # ... other clients and publishers

    async def pick_up_object(self, object_name):
        self.get_logger().info(f'High-level command: Pick up {object_name}')

        # 1. Call the vision service
        request = DetectObject.Request()
        request.object_name = object_name
        future = self.vision_client.call_async(request)
        response = await future
        if not response.success:
            self.get_logger().error('Could not find object')
            return

        # 2. Call the path planner (conceptual)
        # ...

        # 3. Publish to the arm controller (conceptual)
        # ...
```

This modular approach, enabled by `rclpy` and the ROS 2 architecture, is fundamental to building intelligent, capable humanoid robots. In the next chapter, we will discuss how to model the physical structure of a humanoid robot using URDF.