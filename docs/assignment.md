# Assignment brief

This is the text of the end-term project brief, copied from the exam document.

Course: IoT and Robotics (STET302). End-term examinations, December 2026. Maximum marks: 40. Course outcome: CO4.

## Project

Design and simulation of an autonomous mobile manipulator using ROS 2.

<img src="images/expected-robot.png" width="360" alt="The expected robot from the brief">

## Problem statement

Develop a mobile robot that can:

1. Navigate autonomously in an indoor environment.
2. Detect and approach an object.
3. Pick up the object using a gripper.
4. Transport the object to a designated location.
5. Release the object and return to its initial position.

## Robot specifications

| Component | Specification |
|---|---|
| Mobile base | Differential drive or steering |
| Drive wheels | 4 wheels |
| Robotic arm | 3 to 4 revolute joints |
| End effector | 2-finger gripper |
| Sensors | 2D LiDAR, RGB-D camera, IMU |
| Simulation | Gazebo Harmonic |
| Middleware | ROS 2 Jazzy |
| Robot description | URDF/Xacro |
| Manipulation | MoveIt 2 |
| Navigation | Nav2 |

## Expected robot design

The robot must contain these assemblies:

- Mobile chassis
- Wheels
- Vertical mounting structure for the arm
- Shoulder, elbow, wrist, and gripper joints
- Two-finger parallel gripper
- LiDAR mounted on top of the chassis
- Camera mounted near the arm or on the chassis

The students must design their own chassis and mountings. For other individual parts, such as wheels, sensors, and grippers, students can use existing models.
