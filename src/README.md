# The source code

This folder has all the code of the robot. It has five ROS 2 packages. Each package does one part of the work and has its own README.

## The packages

| Package | What it does for the project |
|---|---|
| [mm_description](mm_description/README.md) | The robot model: the chassis, the wheels, the arm, the gripper, and the sensors. |
| [mm_gazebo](mm_gazebo/README.md) | The simulation: the room in Gazebo, and the bridge between Gazebo and ROS. |
| [mm_navigation](mm_navigation/README.md) | The driving: the map of the room, the places, and the Nav2 settings. |
| [mm_moveit_config](mm_moveit_config/README.md) | The arm movement: the MoveIt settings and the named poses. |
| [mm_mission](mm_mission/README.md) | Our Python code: it finds the cube, controls the robot, and does the full task. |

`mm` means "mobile manipulator": a robot that drives and has an arm.

## How the packages work together

```mermaid
flowchart TD
    description["mm_description: robot model"] --> gazebo["mm_gazebo: simulation"]
    description --> moveit["mm_moveit_config: arm movement"]
    gazebo -->|LiDAR and odometry| navigation["mm_navigation: driving"]
    gazebo -->|camera images| mission["mm_mission: the task"]
    mission -->|go to a place| navigation
    mission -->|go to an arm pose| moveit
    navigation -->|wheel speed| gazebo
    moveit -->|joint positions| gazebo
```

1. `mm_gazebo` starts the room and puts the robot from `mm_description` in it.
2. `mm_navigation` uses the LiDAR and the map to find the position of the robot. Then it drives the robot to a place.
3. `mm_moveit_config` tells MoveIt how the arm moves.
4. `mm_mission` gives the commands in the correct order.

## Which file does each step of the mission

| Step | Function | File |
|---|---|---|
| 1. Drive to the pickup table | `go_to` | [navigation.py](mm_mission/mm_mission/navigation.py) |
| 2. Approach the cube | `approach_cube` | [approach.py](mm_mission/mm_mission/approach.py) |
| 3. Pick up the cube | `pick` | [arm.py](mm_mission/mm_mission/arm.py) |
| 4. Back away from the table | `back_away` | [approach.py](mm_mission/mm_mission/approach.py) |
| 5. Drive to the drop-off zone | `go_to` | [navigation.py](mm_mission/mm_mission/navigation.py) |
| 6. Put down the cube | `place` | [arm.py](mm_mission/mm_mission/arm.py) |
| 7. Back away from the cube | `back_away` | [approach.py](mm_mission/mm_mission/approach.py) |
| 8. Drive home | `go_to` | [navigation.py](mm_mission/mm_mission/navigation.py) |

[mission.py](mm_mission/mm_mission/mission.py) calls these functions in this order.

## Where to change something

| To change this | Open this file |
|---|---|
| The size of the robot | [dimensions.xacro](mm_description/urdf/dimensions.xacro) |
| The room, the table, or the cube | [room.sdf](mm_gazebo/worlds/room.sdf) |
| The places where the robot stops | [places.yaml](mm_navigation/config/places.yaml) |
| The driving speed and the distance to obstacles | [nav2_params.yaml](mm_navigation/config/nav2_params.yaml) |
| The arm poses | [mm_robot.srdf](mm_moveit_config/config/mm_robot.srdf) |
| The red color that the camera looks for | [cube_detector.py](mm_mission/mm_mission/cube_detector.py) |
| The order of the steps | [mission.py](mm_mission/mm_mission/mission.py) |

Before you change a file, look in [docs/NAMING.md](../docs/NAMING.md) to see who owns it.

## Files that every package has

| File | What it does |
|---|---|
| `package.xml` | The name of the package, the license, and the list of other packages that it needs. |
| `CMakeLists.txt` | Tells `colcon build` which folders to install. `mm_mission` uses `setup.py` for this, because it is a Python package. |
| `.gitkeep` | An empty file. It kept a folder in git before the folder had other files. You can ignore it. |

## Build and run

Run these commands in the main folder of the repo, not in `src`:

```bash
colcon build --symlink-install
source install/setup.bash
ros2 launch mm_mission bringup.launch.py
```

Wait until Gazebo and RViz are open. Then open a second terminal in the same folder:

```bash
source install/setup.bash
ros2 run mm_mission mission
```
