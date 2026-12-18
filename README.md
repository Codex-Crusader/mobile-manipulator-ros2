# Autonomous Mobile Manipulator (ROS 2 Jazzy)

This is our end-term group project for IoT and Robotics (STET302, CO4). We design and simulate a four-wheel robot that carries a small arm with a two-finger gripper. In Gazebo, the robot finds a red cube, picks it up, carries it to a drop-off zone, puts it down, and drives back to its start position.

![The robot does the full task in Gazebo, at 4 times the real speed](docs/images/full-mission-8-steps.gif)

One full run of the task, at 4 times the real speed. The robot backs away from the cube before it turns, so the cube stays in its place.

The repository holds the plan, the code, the results, and the report. The team wrote the code through the issues, one issue at a time.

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
- The friction of the two fingers holds the cube. We attach nothing to the gripper.
- One Python node runs the steps of the task one after the other.

The reasons for each choice, and what we do if a choice fails, are in [docs/PLAN.md](docs/PLAN.md).

## Demo video and results

- [Demo video](https://github.com/Codex-Crusader/mobile-manipulator-ros2/releases/download/v1.1/mobile-manipulator-demo.mp4): one full run, 2 minutes
- [Results of the test runs](docs/results.md)
- [Report](docs/report.md)

The robot also avoids obstacles that are not on the map. Here, the LiDAR sees the yellow box, and Nav2 plans a new path around it (3 times the real speed):

![The robot drives around an obstacle and around a box that is not on the map](docs/images/obstacle-demo.gif)

## Run the full task

Install the software with [docs/SETUP.md](docs/SETUP.md). Then build the workspace:

```bash
colcon build --symlink-install
source install/setup.bash
```

Start Gazebo, Nav2, MoveIt, RViz, and the cube detector with one command. Wait about 20 seconds, until the terminal shows `Managed nodes are active` two times:

```bash
ros2 launch mm_mission bringup.launch.py
```

Run the mission in a second terminal:

```bash
source install/setup.bash
ros2 run mm_mission mission
```

In RViz, "2D Goal Pose" sends the robot to a position. The small arrow at the left edge shows the MotionPlanning panel of MoveIt. If Nav2 does not start, stop the launch file with Ctrl+C and start it again.

## Packages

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
3. Open the issues, filter by your role label, and pick one whose prerequisites in the map below are complete.

## Prerequisites of each issue

Each issue says which issues must be complete before you do it. The same list is in a note in the issue. You can always prepare your code early on your own branch (section 6 of [docs/NAMING.md](docs/NAMING.md)).

```mermaid
mindmap
  root((Issues))
    Everyone
      #1 Setup of Ubuntu, ROS 2, Gazebo
        needs nothing
    Lead
      #2 Colcon workspace
        needs nothing
      #8 Spawn and drive in Gazebo
        needs #6 and #7
      #20 One launch file
        needs #12 and #15
      #21 Mission node
        needs #13, #17, #19 and #20
      #22 Final test runs and video
        needs #21
    Chassis
      #3 Robot design on paper
        needs nothing
      #4 Chassis and wheels in Xacro
        needs #2 and #3
      #7 Arm and sensors on the chassis
        needs #4 and #5
      #23 Report and slides
        needs #22
    Arm
      #5 Arm and gripper in Xacro
        needs #2 and #3
      #10 Arm control with ros2_control
        needs #8
      #16 Grasp test
        needs #10
    Sim
      #6 Gazebo room
        needs #2
      #9 LiDAR, camera and IMU
        needs #8
      #18 Red cube detector
        needs #9
    Nav
      #11 Map with slam_toolbox
        needs #9
      #12 Nav2 on the saved map
        needs #11
      #13 Waypoint script
        needs #12
      #19 Approach the cube
        needs #18
    MoveIt
      #14 MoveIt configuration
        needs #7
      #15 Arm in Gazebo with MoveIt
        needs #10 and #14
      #17 Pick and place script
        needs #15 and #16
```

## Documents

- [docs/PLAN.md](docs/PLAN.md): the project plan, the design choices, the phases, and the risks.
- [docs/SETUP.md](docs/SETUP.md): how to install Ubuntu 24.04, ROS 2 Jazzy, and Gazebo Harmonic.
- [CONTRIBUTING.md](CONTRIBUTING.md): roles, review buddies, the branch and pull request steps, and the rules for credit.
- [src/README.md](src/README.md): what each package and each file does, and where to find it.
- [docs/NAMING.md](docs/NAMING.md): who owns which file, how to name things, and what to tell an AI agent.
- [docs/assignment.md](docs/assignment.md): the assignment brief as text.

## WSL2 / Gazebo Harmonic Troubleshooting

If Gazebo Sim opens to a black screen or loops on `Requesting list of world names`, export these variables before launching (or add them to `~/.bashrc`):

    export GZ_IP=127.0.0.1
    export GZ_PARTITION=local
    export LIBGL_ALWAYS_SOFTWARE=1
    export QT_QPA_PLATFORM=xcb

Use these variables only on WSL2. On a Linux laptop with an NVIDIA card, `LIBGL_ALWAYS_SOFTWARE=1` can crash Gazebo.
