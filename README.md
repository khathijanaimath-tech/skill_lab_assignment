# ROS 2 Publisher and Subscriber

## 1. Introduction
This project demonstrates communication between two ROS 2 Python nodes using a publisher and subscriber.

The package is created using the ament_python build type.

## 2. Nodes

### Publisher Node
- Node name: talker
- Publishes messages periodically.
- Publishes a message every 1 second.

### Subscriber Node
- Node name: listener
- Subscribes to messages published by the publisher.
- Displays the received messages.

## 3. Topic Details
- Topic Name: /skill_topic
- Message Type: std_msgs/msg/String

## 4. Package Structure
- publisher.py – Publisher node
- subscriber.py – Subscriber node
- skill_lab_launch.py – Launch file
- package.xml – Package dependencies
- setup.py – Package configuration
- setup.cfg – Executable installation configuration

## 5. Build Instructions

```bash
cd ~/ros2_ws
colcon build --packages-select skill_lab_assignment
source install/setup.bash
```

## 6. Run Individual Nodes

Run the publisher:

```bash
ros2 run skill_lab_assignment talker
```

Run the subscriber:

```bash
ros2 run skill_lab_assignment listener
```

## 7. Run Both Nodes Using Launch File

```bash
ros2 launch skill_lab_assignment skill_lab_launch.py
```

## 8. Verify Communication

```bash
ros2 topic list
ros2 topic info /skill_topic
```

## 9. Technologies Used
- Ubuntu 22.04
- ROS 2 Humble
- Python
- ament_python
- std_msgs
