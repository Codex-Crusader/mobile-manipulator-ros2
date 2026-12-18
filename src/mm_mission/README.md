# mm_mission: the task

This package has the Python code of the project. It connects all the other parts: it finds the red cube, drives the robot, moves the arm, and does the full task in the correct order.

## Where the files are

```text
mm_mission/
├── launch/
│   ├── bringup.launch.py
│   └── pick_place_test.launch.py
├── mm_mission/
│   ├── mission.py
│   ├── navigation.py
│   ├── approach.py
│   ├── arm.py
│   ├── cube_detector.py
│   ├── names.py
│   ├── services.py
│   ├── go_to_places.py
│   ├── approach_test.py
│   ├── pick_place_test.py
│   └── __init__.py
├── resource/
│   └── mm_mission
├── rviz/
│   └── bringup.rviz
├── test/
│   └── test_names.py
├── package.xml
├── setup.cfg
└── setup.py
```

The folder `mm_mission` is inside the package `mm_mission`. This is the normal layout of a ROS 2 Python package.

## mm_mission: the Python code

### The main program

| File | What it does for the project |
|---|---|
| [mission.py](mm_mission/mission.py) | Does the full task in eight steps. If a step fails, it prints the name of the step and stops. Start here. |

### The parts that the mission uses

| File | What it does for the project |
|---|---|
| [navigation.py](mm_mission/navigation.py) | `go_to` sends the robot to `home`, `pickup`, or `dropoff` with Nav2. It returns `True` when the robot arrives. |
| [approach.py](mm_mission/approach.py) | `approach_cube` uses the camera to turn to the cube and to stop at the correct distance. `back_away` drives straight back, so the robot has space to turn. |
| [arm.py](mm_mission/arm.py) | `pick` picks up the cube and `place` puts it down. Each one moves the arm and the gripper through the named poses of MoveIt. |
| [cube_detector.py](mm_mission/cube_detector.py) | Finds the biggest red area in the camera image. It publishes the position and the distance of the cube on `/cube/detection`. It runs all the time as its own node. |
| [names.py](mm_mission/names.py) | All the shared names: topics, joints, poses, and places. The code uses the names from here, so a spelling mistake cannot break the connection between two parts. |
| [services.py](mm_mission/services.py) | `call_service` asks a ROS service again when the answer gets lost. Without it, the mission sometimes waited forever at the start. |

Nav2 stops near the table, but not exactly in front of the cube. For this reason, the mission uses the camera for the last part of the way.

### Small test programs

Each program tests one part alone. If the mission fails, use them to find the part with the fault.

| File | What it does for the project |
|---|---|
| [go_to_places.py](mm_mission/go_to_places.py) | Tests the driving: home, pickup, drop-off, and home again. |
| [approach_test.py](mm_mission/approach_test.py) | Tests the approach to the cube one time. |
| [pick_place_test.py](mm_mission/pick_place_test.py) | Tests the arm: it picks up the cube, holds it, moves back, and puts it down. |
| [\_\_init\_\_.py](mm_mission/__init__.py) | An empty file. It tells Python that this folder is a package. |

## launch: start the programs

| File | What it does for the project |
|---|---|
| [bringup.launch.py](launch/bringup.launch.py) | Starts the full system: Gazebo, Nav2, MoveIt, RViz, and the cube detector. It waits 10 s after Gazebo, because the other parts need the data from Gazebo. |
| [pick_place_test.launch.py](launch/pick_place_test.launch.py) | Starts the arm test. Put the robot in front of the cube first. |

## The other folders

| File | What it does for the project |
|---|---|
| [rviz/bringup.rviz](rviz/bringup.rviz) | The RViz layout of the full system: the map, the path, the LiDAR points, the camera image, and the arm. |
| [test/test_names.py](test/test_names.py) | Checks that every name in `names.py` is also in the documents. |
| [resource/mm_mission](resource/mm_mission) | An empty file. ROS 2 needs it to find the package. |

## The package files

| File | What it does for the project |
|---|---|
| [setup.py](setup.py) | Tells `colcon build` what to install. It also makes the commands for `ros2 run`, for example `mission`. |
| [setup.cfg](setup.cfg) | Puts the programs in the folder where `ros2 run` looks for them. |
| [package.xml](package.xml) | The name of the package and the list of other packages that it needs. |

## Try it

Start the full system:

```bash
ros2 launch mm_mission bringup.launch.py
```

Wait until Gazebo and RViz are open. Then run the mission in a second terminal:

```bash
ros2 run mm_mission mission
```
