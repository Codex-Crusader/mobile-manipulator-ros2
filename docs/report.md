# Report: autonomous mobile manipulator with ROS 2

IoT and Robotics (STET302, CO4), end-term project, December 2026.

Team: @Codex-Crusader (Lead), @Ayankazi09 (Chassis), @Mandar444 (Arm), @darkironman (Sim), @Warrior-M13 (Nav), @Aayushhh4518 (MoveIt).

## 1. Problem

A mobile robot must do a small transport task in an indoor room, without a person in control. It must:

1. Navigate to a table.
2. Find a red cube and drive up to it.
3. Pick up the cube with a gripper.
4. Carry the cube to a drop-off zone.
5. Release the cube and return to its start position.

The brief asks for ROS 2 Jazzy, Gazebo Harmonic, URDF with Xacro, MoveIt 2, and Nav2. The full text is in [assignment.md](assignment.md). We chose the simplest solution for each part. The reasons are in section 3 of [PLAN.md](PLAN.md).

## 2. Robot design

![Side view of the first design](images/design-side-view.png)

| Part | Final design |
|---|---|
| Chassis | Box of 0.50 × 0.40 × 0.15 m, 10 kg |
| Wheels | Four wheels, radius 0.08 m, skid steer (differential drive) |
| Arm | Four revolute joints: turret, shoulder, elbow, wrist |
| Gripper | Two fingers with one sliding joint each, 0.06 m opening |
| Sensors | 2D LiDAR on the chassis top, RGB-D camera on the arm column, IMU in the chassis |

The sketch shows the first plan. We changed three things after we tested the model:

- The arm column moved to the front half of the chassis. From the rear half, the arm could not reach the cube.
- The LiDAR moved to the chassis top, at 0.215 m. At its first height it looked over the table.
- The camera moved to the front of the arm column and looks 0.35 rad down.

All sizes, masses, and positions are in [design.md](design.md). Each link has a collision shape and an inertia. Only the IMU has no collision shape.

The room is 6 × 6 m. It has a table with the cube, a green drop-off zone, two obstacles, and a home position in the center.

![The room in Gazebo, top view](images/room-layout-gazebo.png)

## 3. System design

```mermaid
flowchart LR
  GZ["Gazebo: robot, room, sensors"] -- "/scan, /odom, /tf" --> NAV["Nav2 with AMCL"]
  MAP["Saved map"] --> NAV
  GZ -- "/camera/image, /camera/depth_image" --> DET["cube_detector"]
  DET -- "/cube/detection" --> APP["approach_cube"]
  NAV -- "/cmd_vel" --> GZ
  APP -- "/cmd_vel" --> GZ
  MOVE["MoveIt 2 (moveit_py)"] -- "arm and gripper controllers" --> GZ
  MIS["mission"] --> NAV
  MIS --> APP
  MIS --> MOVE
```

| Package | Contents |
|---|---|
| `mm_description` | Robot model, controllers, RViz layouts |
| `mm_gazebo` | Room, bridge between Gazebo and ROS 2, simulation launch file |
| `mm_navigation` | Map, Nav2 parameters, places |
| `mm_moveit_config` | MoveIt configuration and named poses |
| `mm_mission` | Cube detector, approach, arm helpers, mission, launch file for the whole system |

All shared names are in one file, `mm_mission/names.py`. A test compares this file with the documents. So six people could write parts that fit together.

## 4. Navigation

We drove the robot one time through the room and saved a map with slam_toolbox. The resolution is 0.05 m. Against the known room, the mean error of the map is 0.026 m.

![Saved map of the room](images/room-map.png)

- **Position:** AMCL compares the LiDAR scan with the map. It gets the home position as its start pose, so nobody must click in RViz.
- **Drive:** Nav2 plans the path and drives to one of three places from `places.yaml`: home, pickup, and drop-off.
- **Controller:** The default controller (MPPI) sometimes failed with "Failed to make progress" when the robot turned at the goal. We use Regulated Pure Pursuit, which turns on the spot. The same route took 87 s before and 46 s after this change.

## 5. Perception and approach

The detector converts the camera image to HSV, selects the red pixels, and takes the biggest red area. It publishes the horizontal offset from the image center in pixels, and the distance from the depth image. It publishes nothing when there is no cube.

Nav2 stops about 0.8 m from the cube. Then `approach_cube` uses the camera:

1. If there is no cube in the image, the robot turns on the spot, for one full turn at most.
2. The robot turns until the cube is in the middle of the image.
3. The robot drives forward and slows down until the cube is at the grasp distance.

This last part corrects the position error of the navigation.

## 6. Manipulation

The arm has only four joints, so it cannot reach each position with each angle. We do not calculate grasps. The arm moves between five named poses: home, ready, grasp, carry, and place.

![Arm poses of the first plan](images/design-arm-poses.png)

- `pick` opens the gripper, moves to ready and grasp, closes the gripper, and moves to carry.
- `place` moves to place, opens the gripper, and moves to home.
- The arm uses the Pilz PTP planner, so each movement is the same each time. The gripper uses OMPL.
- The friction of the fingers holds the cube. We did not need the DetachableJoint plugin.

## 7. Mission

The mission node does eight steps in order. Each step returns `True` or `False`. If a step fails, the mission prints the name of the step and stops.

1. Drive to the pickup table.
2. Approach the cube.
3. Pick up the cube.
4. Back away from the table.
5. Drive to the drop-off zone.
6. Put down the cube.
7. Back away from the cube.
8. Drive home.

Two commands run the whole task:

```bash
ros2 launch mm_mission bringup.launch.py
ros2 run mm_mission mission
```

![The robot with the cube at the table](images/mission-pick.jpg)

![The cube in the drop-off zone](images/mission-place.jpg)

## 8. Results

We did six final runs of the full mission. 5 of 6 runs succeeded. One run stopped before the first step, because the program waited forever for a lost answer of a ROS service. We fixed this (pull request #61). After the fix, 2 of 2 more runs and the run of the demo video succeeded. One mission takes 77 to 87 s. In each successful run, the cube was inside the drop-off zone and the robot was in the home zone.

In these runs, the robot pushed the cube about 37 cm when it turned away from it, but the cube stayed in the zone. We added a step: the robot backs away from the cube before it turns. After this fix, 5 of 5 runs succeeded, and the cube did not move after the release.

The table of all runs and the tests of each part are in [results.md](results.md).

## 9. Problems and what we learned

| Problem | Cause | Solution |
|---|---|---|
| The robot turned only 132 of 183 degrees | Four wheels must slide sideways in a turn | Less sideways friction, and a wider wheel separation in the drive plugin |
| The right gripper finger did not move in Gazebo | Gazebo does not drive a sliding joint with a negative axis | We turned the finger frame and used a positive axis (PR #46) |
| No arm pose could be planned | The MoveIt configuration had no acceleration limits | We added the limits |
| The arm could not reach the cube | The cube was in the middle of the table | The cube is now 0.10 m from the table edge |
| `moveit_py` crashed in 7 of 10 starts | A fault with simulation time in the start parameters | The program switches to simulation time after the start: 10 of 10 starts work |
| Arm movements stopped with a time error on a busy laptop | MoveIt uses the wall clock, and Gazebo was slower than real time | MoveIt waits longer |
| The approach and the drive back stopped immediately | The node had an old clock value, or no clock value | These steps wait for a new clock message first |
| The mission sometimes waited forever at the start | The answer of a ROS service got lost, and the program had no time limit | The program repeats the call until there is an answer: 24 of 24 starts work |
| The robot pushed the cube away after it put the cube down | The robot turns around a point in front of its center, so its body swings forward | The robot drives back 0.5 m before it turns: the cube moved 37 cm before, and 0 cm now |
| The position in the map is wrong by 0.05 to 0.3 m after a drive | The robot turns around a point in front of its center, and the odometry does not see this | Not solved. The camera corrects the position at the table |

What we learned:

- Check the whole behavior, not only the end result. Our check said "the cube is in the zone", but the video showed that the robot pushed it.
- Test each part alone first. When the full mission failed, we knew that the fault was in the connection between two parts.
- Agree on names and sizes before the work starts.
- Simulation time is a frequent cause of faults. Each node must use it.

## 10. Contribution

This table shows the closed issues and the merged pull requests of each member.

| Member | Role | Issues | Pull requests | Work |
|---|---|---|---|---|
| @Codex-Crusader | Lead | #2, #8, #13, #15, #16, #18, #19, #20, #21, #22 | #27, #28, #32, #39, #40, #41, #46, #51 to #63 | Workspace, first room, driving in Gazebo, reviews, launch file for the whole system, mission, final tests. Completed the issues of Day 2 and Day 3 that were still open on the last day |
| @Ayankazi09 | Chassis | #3, #4, #7 | #37, #42, #44 | Robot design and drawings, chassis and wheels, arm and sensors on the chassis |
| @Mandar444 | Arm | #5, #10 | #29, #45 | Arm and gripper model, controllers with ros2_control |
| @darkironman | Sim | #6, #9 | #38, #43, #50 | Room layout, LiDAR, camera and IMU, RViz layout for the sensors |
| @Warrior-M13 | Nav | #11, #12 | #49, part of #51 | Map of the room, Nav2 configuration and launch file |
| @Aayushhh4518 | MoveIt | #14, #17 | #48, part of #58 | MoveIt configuration with the named poses, pick and place helpers |

Issue #1 (setup) belongs to everyone.

## 11. How to run the project

[SETUP.md](SETUP.md) shows how to install the software. Then build the workspace and run the two commands in section 7.
