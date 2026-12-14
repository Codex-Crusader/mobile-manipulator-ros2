# Project plan

This plan tells the team what we build, how we keep it simple, who does what, and in what order. The task list lives in the GitHub issues. Each issue in this plan has its number, so you can find it.

## 1. The demo we must show

At the end, the examiner sees this run in Gazebo, with no human input after the start:

1. The robot starts at the home position in a room with walls.
2. Nav2 drives the robot to the pickup position, in front of a low table.
3. The camera finds the red cube on the table. The robot turns until the cube is in the middle of the image, then drives forward slowly until the cube is at grasp distance.
4. The arm moves to the grasp pose, the gripper closes, and the arm lifts the cube to the carry pose.
5. Nav2 drives the robot to the drop-off zone.
6. The arm moves to the place pose and the gripper opens. The cube stays in the drop-off zone.
7. The arm goes back to its home pose, and Nav2 drives the robot back to the home position.

## 2. Scope

In scope:

- One room, one table, one red cube, one drop-off zone.
- A robot that we model ourselves with simple shapes (boxes and cylinders).
- A map that we make once and save in the repository.
- Fixed named poses for the arm.

Out of scope (we do not do these):

- Real hardware.
- Many objects, objects of other colors, or object recognition with machine learning.
- Grasp planning, or picking an object from any position.
- Exploring an unknown room during the demo.

## 3. Design choices

Each choice is the simplest one that still meets the brief. The fallback is what we do if the choice does not work in time.

| Topic | Our choice | Why it is simple | Fallback |
|---|---|---|---|
| Robot model | Boxes and cylinders in Xacro | No CAD files, no mesh errors | None needed |
| Base drive | Gazebo DiffDrive plugin with 2 wheels on each side | About 15 lines of XML. It uses `/cmd_vel` as a plain Twist, the same as Nav2 Jazzy and the keyboard tool | Lower the wheel friction if the robot does not turn well |
| Arm control | gz_ros2_control with `arm_controller` and `gripper_controller` | MoveIt needs ros2_control. The Setup Assistant writes most of the controller file | None needed |
| Gripper | Two prismatic finger joints, both in `gripper_controller` | No mimic joints, which often break in Gazebo | None needed |
| Map | Drive with the keyboard once, save the map with slam_toolbox | Standard tutorial steps | Draw a simple map image by hand |
| Navigation | Nav2 with default parameters, goals from `nav2_simple_commander` | Python, about 30 lines for three goals | Send goals by hand in RViz for the demo |
| Detection | OpenCV color threshold in HSV on the camera image, distance from the depth image | A first OpenCV tutorial does this | Place the cube at a known spot and skip detection for the final approach |
| Approach | Turn and drive with `/cmd_vel` until the cube is centered and close | No Nav2 tuning near the table | Stop at a fixed pickup pose and trust it |
| Arm motion | MoveIt with named poses only, called from `moveit_py` | No inverse kinematics problems with a 4-joint arm | Send the same joint positions straight to `arm_controller` |
| Grasp | Friction grasp with a light cube | Real physics | Gazebo DetachableJoint plugin: attach the cube when the gripper closes, detach when it opens |
| Mission | One Python node that calls the steps in order | A plain list of steps, no state machine library | Run the steps by hand, one script at a time |

## 4. Robot design

The brief says that we design the chassis and the mounts ourselves. Issue #3 fixes the final numbers. These are starting numbers that fit together. The team can change them.

| Part | Starting size | Starting mass |
|---|---|---|
| Chassis box | 0.50 m long, 0.40 m wide, 0.15 m high | 10 kg |
| Wheels (4) | radius 0.08 m, width 0.05 m | 0.5 kg each |
| Wheel positions | 0.30 m between front and rear axle, 0.45 m between left and right wheel centers | |
| Arm column | 0.08 m square, 0.25 m high, on the rear half of the chassis | 1 kg |
| Upper arm | 0.25 m | 0.5 kg |
| Forearm | 0.20 m | 0.4 kg |
| Wrist and gripper | 0.10 m, fingers open to 0.06 m | 0.2 kg |
| LiDAR | cylinder on the front of the chassis top | 0.2 kg |
| RGB-D camera | small box on the front of the column, tilted down a little | 0.1 kg |
| IMU | small box inside the chassis center | 0.01 kg |
| Cube | 0.04 m side | 0.05 kg |
| Table | 0.30 m high | static |

Two rules that prevent most Gazebo problems:

- Every link must have an `<inertial>` block with a mass and an inertia. If a link has no inertia, Gazebo ignores it or the robot falls apart.
- Limit the LiDAR angle to the front 230 degrees, so the LiDAR does not see the arm column. If it sees the column, Nav2 thinks that the robot is always next to a wall.

### Names we all use

Agree on these names now. If two people use different names, the parts do not connect.

| Kind | Names |
|---|---|
| Frames | `base_footprint`, `base_link`, `lidar_link`, `camera_link`, `imu_link`, `gripper_link` |
| Wheel joints | `front_left_wheel_joint`, `front_right_wheel_joint`, `rear_left_wheel_joint`, `rear_right_wheel_joint` |
| Arm joints | `turret_joint`, `shoulder_joint`, `elbow_joint`, `wrist_joint` |
| Finger joints | `left_finger_joint`, `right_finger_joint` |
| Controllers | `joint_state_broadcaster`, `arm_controller`, `gripper_controller` |
| MoveIt groups | `arm`, `gripper` |
| Named poses | arm: `home`, `ready`, `grasp`, `carry`, `place`. gripper: `open`, `closed` |
| Topics | `/cmd_vel`, `/odom`, `/scan`, `/imu`, `/camera/image`, `/camera/depth_image`, `/camera/camera_info`, `/joint_states`, `/clock` |
| Our topic | `/cube/detection` |
| Places on the map | `home`, `pickup`, `dropoff`, saved in `mm_navigation/config/places.yaml` |

`/cube/detection` is a `geometry_msgs/msg/Point`. `x` is how far the cube center is from the image center, in pixels (negative means left). `z` is the distance to the cube in meters, from the depth image. `y` is always 0. The detector publishes only when it sees the cube.

## 5. How the parts talk

```mermaid
flowchart LR
  subgraph Gazebo
    W[Room, table, cube]
    R[Robot: DiffDrive, LiDAR, camera, IMU, gz_ros2_control]
  end
  B[ros_gz_bridge]
  R <--> B
  B -- /scan, /odom, /tf --> NAV[Nav2]
  B -- /camera/image, /camera/depth_image --> DET[cube_detector]
  DET -- /cube/detection --> M[mission node]
  M -- goals --> NAV
  NAV -- /cmd_vel --> B
  M -- /cmd_vel during approach --> B
  M -- named poses --> MV[MoveIt]
  MV -- trajectories --> C[arm_controller and gripper_controller]
  C --> R
```

The mission node is one Python file. It imports small helpers that other roles write and test alone first:

- `go_to(place)` from the Nav role sends Nav2 to `home`, `pickup`, or `dropoff`.
- `approach_cube()` from the Nav role uses `/cube/detection` and `/cmd_vel`.
- `pick()` and `place()` from the MoveIt role move the arm and the gripper through the named poses.

Each helper also has its own small script, so its owner can test it without the mission node.

## 6. Roles

| Role | Issues | Review buddy |
|---|---|---|
| Lead | #2, #20, #21, #22 | MoveIt |
| Chassis | #3, #4, #7, #8 | Arm |
| Arm | #5, #10, #16, #23 | Chassis |
| Sim | #6, #9, #18 | Nav |
| Nav | #11, #12, #13, #19 | Sim |
| MoveIt | #14, #15, #17 | Lead |

Issue #1 (setup) belongs to everyone. Every member also writes the report section about their own issues and does one of the final test runs.

## 7. Phases

Each phase is a GitHub milestone. The share of time is a guide. When we know the submission date, the Lead puts a due date on each milestone.

| Phase | Issues | Share of time | Done when |
|---|---|---|---|
| 1. Setup and design | #1, #2, #3 | 15% | Everyone runs Gazebo, the workspace builds, the design numbers are agreed |
| 2. Robot model | #4, #5, #6, #7 | 20% | The full robot shows in RViz and the room opens in Gazebo |
| 3. Robot in Gazebo | #8, #9, #10 | 20% | The robot drives, the sensors show in RViz, the arm moves |
| 4. Skills | #11 to #19 | 30% | Each skill works alone: navigation, detection, approach, pick and place |
| 5. Integration and submission | #20 to #23 | 15% | The full task runs from one command, the video and the report are done |

### Order of the issues

An arrow means "must be done before". The bot in this repository enforces it: see [CONTRIBUTING.md](../CONTRIBUTING.md).

```mermaid
flowchart TD
  I1["#1 Setup (everyone)"]
  I2["#2 Workspace"]
  I2 --> I4["#4 Chassis Xacro"]
  I3["#3 Design on paper"] --> I4
  I2 --> I5["#5 Arm Xacro"]
  I3 --> I5
  I2 --> I6["#6 Gazebo room"]
  I4 --> I7["#7 Arm and sensors on chassis"]
  I5 --> I7
  I6 --> I8["#8 Spawn and drive"]
  I7 --> I8
  I8 --> I9["#9 Sensors in Gazebo"]
  I8 --> I10["#10 Arm controllers"]
  I9 --> I11["#11 Map"]
  I11 --> I12["#12 Nav2"]
  I12 --> I13["#13 Waypoints"]
  I10 --> I14["#14 MoveIt config"]
  I14 --> I15["#15 MoveIt in Gazebo"]
  I10 --> I16["#16 Grasp test"]
  I15 --> I17["#17 Pick and place"]
  I16 --> I17
  I9 --> I18["#18 Cube detector"]
  I18 --> I19["#19 Approach"]
  I12 --> I20["#20 One launch file"]
  I15 --> I20
  I13 --> I21["#21 Mission node"]
  I17 --> I21
  I19 --> I21
  I20 --> I21
  I21 --> I22["#22 Test runs and video"]
  I22 --> I23["#23 Report and slides"]
```

Issue #1 blocks no single issue, so one slow install does not stop the team. But each member needs a working install before they start their own issues.

The longest chain is #2, #4, #7, #8, #9, #11, #12, #13, #21, #22, #23. A delay on this chain delays the whole project. The Lead watches it most.

### While you wait

Some roles start late because their issues depend on others. Use the wait to learn your tools with the official tutorials. Then your issue is fast when it opens.

| Role | Learn this while you wait |
|---|---|
| Nav | Nav2 "Getting Started" with the TurtleBot3 simulation, and slam_toolbox |
| MoveIt | MoveIt 2 "Getting Started" and the MoveIt Setup Assistant tutorial for Jazzy |
| Sim | Gazebo Harmonic "Building your own robot" and "Sensors" tutorials, and an OpenCV color detection tutorial |
| Arm | ros2_control basics and the gz_ros2_control demo examples |
| Lead | ROS 2 launch files in Python, and `nav2_simple_commander` |

## 8. Risks

| Risk | What we do |
|---|---|
| Setup fails on a laptop, or Gazebo is black in WSL2 | Follow the troubleshooting part of [SETUP.md](SETUP.md). If it still fails, use a lab PC or pair with a teammate. |
| The robot falls through the floor, shakes, or flies away | Check that every link has an inertia and a sensible mass. Use one small Xacro macro for box inertia and one for cylinder inertia. Many URDF tutorials give these macros. |
| The robot does not turn with four wheels | Lower the wheel friction (`mu2`) or make the wheel track wider. |
| Nav2 refuses to go near the table | Put the pickup pose 0.6 m in front of the table. The camera approach does the last part. |
| The cube slips out of the gripper | Use the DetachableJoint fallback from section 3. |
| MoveIt cannot plan to a named pose | Check the joint limits and the collision matrix in the Setup Assistant. Make the pose less extreme. |
| The laptop is too slow | Lower the camera resolution and the LiDAR rate. Close other programs. |
| Messages from other teams appear on our topics | Set `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`, as in SETUP.md. |
| A time error in TF or "message too old" warnings | Set `use_sim_time` to true for every node. |
| A teammate falls behind | They tell their buddy in the issue after one day. After three days, the Lead can move the issue to someone else. |

## 9. What we submit

- This repository, with the code for all five packages.
- A demo video of one full run (issue #22).
- A table of six test runs, one by each member, with the result of each run (issue #22).
- The report and the slides (issue #23), with a section from every member.
