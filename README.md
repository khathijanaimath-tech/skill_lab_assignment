# ROS 2 Publisher and Subscriber

**Author:** Khathija Nahimath
**Package Name:** `skill_lab_assignment`
**Build Type:** `ament_python`
**ROS 2 Distribution:** Humble

## 1. Introduction

This project demonstrates communication between two Python nodes using the ROS 2 publisher-subscriber communication mechanism.

The package is developed using the `ament_python` build type. It contains one publisher node that periodically publishes messages and one subscriber node that receives and displays those messages.

Both nodes can be executed independently using `ros2 run` or launched together using a single `ros2 launch` command.

## 2. Objective

- Create a ROS 2 package using `ament_python`.
- Implement a Python publisher node.
- Implement a Python subscriber node.
- Establish communication through a common topic.
- Configure both nodes as ROS 2 executables.
- Create a launch file to start both nodes simultaneously.

## 3. Node Description

### Publisher Node

- **Node Name:** `talker`
- **File:** `publisher.py`
- Publishes messages periodically.
- Publishes one message every 1 second.
- Uses a message counter to identify each published message.

### Subscriber Node

- **Node Name:** `listener`
- **File:** `subscriber.py`
- Subscribes to the publisher's topic.
- Receives messages using a callback function.
- Displays received messages using the ROS 2 logger.

## 4. Topic Details

| Parameter | Description |
|---|---|
| Topic Name | `/skill_topic` |
| Message Type | `std_msgs/msg/String` |
| Publishing Frequency | 1 Hz |
| Publisher Node | `talker` |
| Subscriber Node | `listener` |

## 5. Package Structure

```text
skill_lab_assignment/
├── launch/
│   └── skill_lab_launch.py
├── resource/
│   └── skill_lab_assignment
├── skill_lab_assignment/
│   ├── __init__.py
│   ├── publisher.py
│   └── subscriber.py
├── test/
│   ├── test_copyright.py
│   ├── test_flake8.py
│   └── test_pep257.py
├── package.xml
├── setup.cfg
├── setup.py
└── README.md
```

## 6. Software Requirements

- Ubuntu 22.04
- ROS 2 Humble
- Python 3
- colcon build tool
- `rclpy`
- `std_msgs`
- `ament_python`

## 7. Build Instructions

Source the ROS 2 environment:

```bash
source /opt/ros/humble/setup.bash
```

Navigate to the ROS 2 workspace:

```bash
cd ~/ros2_ws
```

Build the package:

```bash
colcon build --packages-select skill_lab_assignment
```

Source the workspace:

```bash
source install/setup.bash
```

## 8. Run Individual Nodes

### Run Publisher

```bash
ros2 run skill_lab_assignment talker
```

### Run Subscriber

Open another terminal, source the ROS 2 and workspace environments, and execute:

```bash
ros2 run skill_lab_assignment listener
```

## 9. Run Both Nodes Using Launch File

The launch file starts both publisher and subscriber nodes together.

Execute:

```bash
ros2 launch skill_lab_assignment skill_lab_launch.py
```

Both nodes run simultaneously in the same terminal.

## 10. Verify Communication

List available topics:

```bash
ros2 topic list
```

Display topic information:

```bash
ros2 topic info /skill_topic
```

Display messages published on the topic:

```bash
ros2 topic echo /skill_topic
```

## 11. Sample Execution Output

**Publisher Output:**

```text
Publishing: Hello from ROS 2! Message 0
Publishing: Hello from ROS 2! Message 1
Publishing: Hello from ROS 2! Message 2
```

**Subscriber Output:**

```text
Received: Hello from ROS 2! Message 0
Received: Hello from ROS 2! Message 1
Received: Hello from ROS 2! Message 2
```

## 12. Conclusion

This project successfully demonstrates publisher-subscriber communication in ROS 2 using Python.

The publisher periodically sends String messages through the `/skill_topic` topic, while the subscriber receives and displays the messages.

Both nodes can be executed independently using `ros2 run` and simultaneously using a ROS 2 launch file.
