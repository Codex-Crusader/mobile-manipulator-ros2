# mm_gazebo: the simulation

This package makes the world of the robot. It starts the room in Gazebo, puts the robot in it, and connects Gazebo to ROS. We have no real robot, so every test of the project runs here.

## Where the files are

```text
mm_gazebo/
├── config/
│   └── bridge.yaml
├── launch/
│   ├── sim.launch.py
│   └── world.launch.py
├── worlds/
│   └── room.sdf
├── CMakeLists.txt
└── package.xml
```

## worlds: the room

| File | What it does for the project |
|---|---|
| [room.sdf](worlds/room.sdf) | The room of 6 m by 6 m and everything in it. It also starts the physics and the sensors of Gazebo. |

These things are in the room. The positions are in meters. The robot starts at (0, 0).

| Object | Position (x, y) | Why it is there |
|---|---|---|
| Four walls | 3 m from the center | The LiDAR needs them to find the position of the robot. |
| Table, 0.3 m high | (-1.8, 1.8) | The cube stands on it. |
| Red cube, 4 cm, 50 g | (-1.65, 1.8) | The robot must move it. It is near the table edge, so the arm can reach it. |
| Yellow border | (-1.8, 1.8) | Shows the pickup zone. |
| Green area | (1.8, 1.8) | Shows the drop-off zone. |
| Blue border | (0, 0) | Shows the home zone. |
| Two boxes | (0, -1.0) and (1.8, -1.5) | Obstacles for the navigation. |

The borders and the green area are only paint. The robot can drive over them.

## launch: start the simulation

| File | What it does for the project |
|---|---|
| [sim.launch.py](launch/sim.launch.py) | Starts the full simulation: the room, the robot, the bridge, and then the arm controllers. The other parts of the project need this first. |
| [world.launch.py](launch/world.launch.py) | Starts only the room, without the robot. `sim.launch.py` uses this file. |

## config: the bridge between Gazebo and ROS

Gazebo and ROS have different message systems. The bridge translates the messages.

| File | What it does for the project |
|---|---|
| [bridge.yaml](config/bridge.yaml) | The list of topics that the bridge translates. |

| Topic | Direction | What it is for |
|---|---|---|
| `/cmd_vel` | ROS to Gazebo | The speed command for the wheels. |
| `/odom`, `/tf` | Gazebo to ROS | How far the robot moved. |
| `/scan` | Gazebo to ROS | The LiDAR distances, for Nav2. |
| `/camera/image`, `/camera/depth_image` | Gazebo to ROS | The color and the distance images, for the cube detector. |
| `/camera/camera_info` | Gazebo to ROS | The data of the camera lens. Our code does not use it now. |
| `/imu` | Gazebo to ROS | The turn rate and the acceleration. Our code does not use it now. |
| `/joint_states` | Gazebo to ROS | The wheel positions. |
| `/clock` | Gazebo to ROS | The simulation time. All nodes must use this clock. |

## Try it

```bash
ros2 launch mm_gazebo sim.launch.py
```

To drive with the keyboard, run this in a second terminal:

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```
