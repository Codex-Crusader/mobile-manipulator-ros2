# mm_navigation: the driving

This package lets the robot drive to a place without a person. It has the map of the room, the list of places, and the settings of Nav2. Nav2 is the ROS 2 software that plans a path and drives around obstacles.

This package has only settings. The Python code that sends the robot to a place is [navigation.py](../mm_mission/mm_mission/navigation.py) in `mm_mission`.

## Where the files are

```text
mm_navigation/
├── config/
│   ├── nav2_params.yaml
│   └── places.yaml
├── launch/
│   └── navigation.launch.py
├── maps/
│   ├── room.pgm
│   └── room.yaml
├── CMakeLists.txt
└── package.xml
```

## maps: the map of the room

We drove the robot through the room one time, and `slam_toolbox` made this map from the LiDAR data.

| File | What it does for the project |
|---|---|
| [room.pgm](maps/room.pgm) | The map as an image. Black is a wall or an object, white is free floor, and gray is unknown. |
| [room.yaml](maps/room.yaml) | Tells Nav2 how to read the image. One pixel is 5 cm. It also sets the position of the image in the room. |

## config: the settings

| File | What it does for the project |
|---|---|
| [places.yaml](config/places.yaml) | The position and the direction of `home`, `pickup`, and `dropoff`. The mission uses only these names, so you can move a place without a change in the code. |
| [nav2_params.yaml](config/nav2_params.yaml) | All the settings of Nav2. The table below shows the important parts. |

| Part of `nav2_params.yaml` | What it does |
|---|---|
| `amcl` | Compares the LiDAR with the map to find the position of the robot. The start position is home. |
| `planner_server` | Plans the path from the robot to the goal. |
| `controller_server` | Follows the path at a maximum of 0.4 m/s. The goal tolerance is 0.10 m, because the arm and the camera need a good stop position. |
| `global_costmap`, `local_costmap` | Mark the areas near obstacles, so the path stays away from them. The LiDAR also adds objects that are not on the map. |
| `behavior_server` | Tries to free the robot when it cannot continue: it turns, moves back, or waits. |

We use the Regulated Pure Pursuit controller and not the default one (MPPI). It turns on the spot at the goal and needs less CPU. MPPI turned too slowly and failed.

## launch: start the navigation

| File | What it does for the project |
|---|---|
| [navigation.launch.py](launch/navigation.launch.py) | Starts Nav2 with our map and our settings. |

## Try it

Start the simulation first (`ros2 launch mm_gazebo sim.launch.py`). Then run these commands, each in its own terminal:

```bash
ros2 launch mm_navigation navigation.launch.py
ros2 run mm_mission go_to_places
```

The robot drives to the pickup table, to the drop-off zone, and home again.
