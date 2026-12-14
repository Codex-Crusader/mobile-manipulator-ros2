# Autonomous Mobile Manipulator (ROS 2 Jazzy)

This is our end-term group project for IoT and Robotics (STET302, CO4). We design and simulate a four-wheel robot that carries a small arm with a two-finger gripper. In Gazebo, the robot finds a red cube, picks it up, carries it to a drop-off zone, puts it down, and drives back to its start position.

The repository holds the plan and the task list. The team writes the code through the issues, one issue at a time.

<img src="docs/images/expected-robot.png" width="360" alt="The expected robot: a wheeled chassis, a vertical column, and an arm with a two-finger gripper">

## What the robot must do

1. Navigate on its own in an indoor room.
2. Find the cube and drive up to it.
3. Pick up the cube with the gripper.
4. Carry the cube to the drop-off zone.
5. Put the cube down and go back to the start position.

## Robot specification (from the brief)

| Part | Our choice |
|---|---|
| Mobile base | Differential drive (skid steer) |
| Drive wheels | 4 wheels |
| Robotic arm | 4 revolute joints: turret, shoulder, elbow, wrist |
| End effector | 2-finger parallel gripper |
| Sensors | 2D LiDAR, RGB-D camera, IMU |
| Simulation | Gazebo Harmonic |
| Middleware | ROS 2 Jazzy on Ubuntu 24.04 |
| Robot description | URDF with Xacro |
| Manipulation | MoveIt 2 |
| Navigation | Nav2 |

We design the chassis, the arm column, and the sensor mounts ourselves. For wheels, sensors, and the gripper, we can use simple shapes or existing models.

## How we keep it simple

- The object is one red cube. The camera finds it by its color with OpenCV. We use no machine learning.
- We drive the robot once with the keyboard and save a map with slam_toolbox. After that, Nav2 uses the saved map.
- Home, pickup, and drop-off are three fixed positions on the map.
- The arm moves only between named poses (home, ready, grasp, carry, place) that we make in the MoveIt Setup Assistant. We do no grasp planning.
- The Gazebo DiffDrive plugin turns the four wheels. It listens on `/cmd_vel`, the same topic that the keyboard and Nav2 use.
- If the cube slips out of the gripper in Gazebo, we attach it to the gripper with the Gazebo DetachableJoint plugin.
- One Python node runs the steps of the task one after the other.

The reasons for each choice, and what we do if a choice fails, are in [docs/PLAN.md](docs/PLAN.md).

## Planned packages

The repository root is the colcon workspace. The packages go in `src/`.

| Package | Contents |
|---|---|
| `mm_description` | Robot model (URDF and Xacro), RViz configuration |
| `mm_gazebo` | Room world, ROS and Gazebo bridge configuration, simulation launch file |
| `mm_moveit_config` | MoveIt configuration, made by the MoveIt Setup Assistant |
| `mm_navigation` | Saved map, Nav2 parameters, navigation launch file |
| `mm_mission` | Cube detector, approach, arm pick and place, mission node, the launch file that starts everything |

`mm` is short for mobile manipulator.

## Team

| Role | Member | Main work |
|---|---|---|
| Lead | @Codex-Crusader | Workspace, driving in Gazebo, launch files, mission node, final test, demo video |
| Chassis | @Ayankazi09 | Robot design, chassis and wheels, arm and sensor mounts, report and slides |
| Arm | @Mandar444 | Arm and gripper model, arm controllers, grasp test |
| Sim | @darkironman | Gazebo world, sensors, cube detector |
| Nav | @Warrior-M13 | Map, Nav2, waypoints, approach to the cube |
| MoveIt | @Aayushhh4518 | MoveIt configuration, named poses, pick and place |

Every issue has a role label, for example `role: nav`, and a milestone for its day. We finish on Friday, 18 December 2026. The day-by-day schedule is in section 7 of [docs/PLAN.md](docs/PLAN.md).

## Where to start

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/NAMING.md](docs/NAMING.md). They explain how we work together without breaking the code of others.
2. Install the software with [docs/SETUP.md](docs/SETUP.md), then tick the box for your role in issue #1.
3. Open the issues, filter by your role label, and pick one that has the `ready` label.

## Documents

- [docs/PLAN.md](docs/PLAN.md): the project plan, the design choices, the phases, and the risks.
- [docs/SETUP.md](docs/SETUP.md): how to install Ubuntu 24.04, ROS 2 Jazzy, and Gazebo Harmonic.
- [CONTRIBUTING.md](CONTRIBUTING.md): roles, review buddies, the branch and pull request steps, and the rules for credit.
- [docs/NAMING.md](docs/NAMING.md): who owns which file, how to name things, and what to tell an AI agent.
- [docs/assignment.md](docs/assignment.md): the assignment brief as text.
