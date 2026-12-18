# mm_moveit_config: the arm movement

This package tells MoveIt about our arm. MoveIt is the ROS 2 software that plans how the arm moves from one pose to another. It also checks that the arm does not hit the robot itself.

The MoveIt Setup Assistant made most of these files. After that, we set the poses and the limits, and we added the launch file for Gazebo.

This package has only settings. The Python code that moves the arm is [arm.py](../mm_mission/mm_mission/arm.py) in `mm_mission`.

## Where the files are

```text
mm_moveit_config/
├── config/
│   ├── mm_robot.srdf
│   ├── mm_robot.urdf.xacro
│   ├── moveit_controllers.yaml
│   ├── joint_limits.yaml
│   ├── kinematics.yaml
│   ├── pilz_cartesian_limits.yaml
│   ├── ros2_controllers.yaml
│   ├── initial_positions.yaml
│   └── moveit.rviz
├── launch/
│   ├── moveit_gazebo.launch.py
│   ├── demo.launch.py
│   ├── move_group.launch.py
│   ├── moveit_rviz.launch.py
│   ├── rsp.launch.py
│   ├── spawn_controllers.launch.py
│   ├── setup_assistant.launch.py
│   └── warehouse_db.launch.py
├── .setup_assistant
├── CMakeLists.txt
└── package.xml
```

## config: the settings

| File | What it does for the project |
|---|---|
| [mm_robot.srdf](config/mm_robot.srdf) | The most important file here. It sets the groups `arm` and `gripper`, the named poses, and the parts that may touch each other. |
| [mm_robot.urdf.xacro](config/mm_robot.urdf.xacro) | Loads the robot model from `mm_description`. It uses fake joints for the demo, and the Gazebo joints for the mission. |
| [moveit_controllers.yaml](config/moveit_controllers.yaml) | Tells MoveIt which controllers move the arm and the gripper. It also lets MoveIt wait longer when Gazebo is slow. |
| [joint_limits.yaml](config/joint_limits.yaml) | The maximum speed and acceleration of each joint. MoveIt could not plan a pose before we added the acceleration limits. |
| [kinematics.yaml](config/kinematics.yaml) | Selects the program that calculates the joint angles for a gripper position. |
| [pilz_cartesian_limits.yaml](config/pilz_cartesian_limits.yaml) | Speed limits for the Pilz planner. The mission uses this planner, because the arm then takes the same path each time. |
| [ros2_controllers.yaml](config/ros2_controllers.yaml) | The controllers for the demo without Gazebo. In Gazebo, the project uses `controllers.yaml` in `mm_description`. |
| [initial_positions.yaml](config/initial_positions.yaml) | The Setup Assistant made this file. The project does not use it. |
| [moveit.rviz](config/moveit.rviz) | The RViz layout with the MoveIt panel. |

These are the named poses. The mission uses them by name.

| Group | Pose | What the robot does in it |
|---|---|---|
| `arm` | `home` | The arm points straight up. The robot starts with this pose. |
| `arm` | `ready` | The gripper is 13 cm above the cube. |
| `arm` | `grasp` | The gripper is at the cube. |
| `arm` | `carry` | The arm is folded above the chassis, so the robot can drive with the cube. |
| `arm` | `place` | The gripper is low in front of the robot, to put down the cube. |
| `gripper` | `open` | Each finger moves 3 cm outward. |
| `gripper` | `closed` | The fingers are together. With a cube between them, they hold it by friction. |

## launch: start MoveIt

We use these two files:

| File | What it does for the project |
|---|---|
| [moveit_gazebo.launch.py](launch/moveit_gazebo.launch.py) | Starts MoveIt and RViz for the arm in Gazebo. The full system uses this file. Start the simulation first. |
| [demo.launch.py](launch/demo.launch.py) | Starts MoveIt and RViz with a fake arm, without Gazebo. Use it to test a pose quickly. |

The Setup Assistant also made these files. `demo.launch.py` starts the same parts, so you do not need to run them alone:

| File | What it does |
|---|---|
| [move_group.launch.py](launch/move_group.launch.py) | Starts only the main MoveIt node. |
| [moveit_rviz.launch.py](launch/moveit_rviz.launch.py) | Starts only RViz with the MoveIt panel. |
| [rsp.launch.py](launch/rsp.launch.py) | Starts only the node that publishes the positions of the robot parts. |
| [spawn_controllers.launch.py](launch/spawn_controllers.launch.py) | Starts only the controllers. |
| [setup_assistant.launch.py](launch/setup_assistant.launch.py) | Opens the Setup Assistant to change this package. |
| [warehouse_db.launch.py](launch/warehouse_db.launch.py) | Starts a database for saved plans. The project does not use it. |

## The other file

| File | What it does for the project |
|---|---|
| [.setup_assistant](.setup_assistant) | Tells the Setup Assistant which robot model this package uses. |

## Try it

```bash
ros2 launch mm_moveit_config demo.launch.py
```

In RViz, select a pose as the goal state. Then click "Plan & Execute". For more steps, read [docs/moveit_guide.md](../../docs/moveit_guide.md).
