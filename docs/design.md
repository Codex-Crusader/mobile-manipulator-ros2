# Robot and Room Design

This document records the dimensions, masses, sensor heights, grasp distance, arm pose angles, and sketches for issue #3. These numbers drive the Xacro models (`#4`, `#5`, `#7`), Gazebo world (`#6`), MoveIt configuration (`#14`), and camera approach (`#19`).

## 1. Dimensions and Masses

All lengths are in meters (m) and all masses are in kilograms (kg).

| Part | Shape | Size / Dimensions | Mass | Position / Notes |
|---|---|---|---|---|
| Chassis (`base_link`) | Box | `0.50` (L) × `0.40` (W) × `0.15` (H) | `10.0` | Centered at `z = 0.125` above `base_footprint` (`0.05` ground clearance) |
| Wheels (4×) | Cylinder | Radius `0.08`, width `0.05` | `0.5` each | Wheelbase `0.30` (X), wheel separation `0.45` (Y), axle at `z = 0.08` |
| Arm column | Box | `0.08` × `0.08` × `0.25` (H) | `1.0` | On the chassis top at `x = 0.10` from `base_link` (front half), so the arm reaches the cube (`#7`) |
| Arm base flange | Cylinder | Radius `0.045`, height `0.02` | `0.2` | Fixed on top of the arm column |
| Turret (`turret_link`) | Cylinder | Radius `0.04`, height `0.06` | `0.3` | Rotates around Z (`turret_joint`) |
| Upper arm (`upper_arm_link`) | Box | `0.05` × `0.05` × `0.25` (L) | `0.5` | Pitches around Y (`shoulder_joint`) |
| Forearm (`forearm_link`) | Box | `0.04` × `0.04` × `0.20` (L) | `0.4` | Pitches around Y (`elbow_joint`) |
| Wrist (`wrist_link`) | Box | `0.035` × `0.035` × `0.04` (L) | `0.08` | Pitches around Y (`wrist_joint`) |
| Gripper palm | Box | `0.03` × `0.08` × `0.02` | `0.08` | Fixed to `wrist_link` |
| Gripper fingers (2×) | Box | `0.02` × `0.01` × `0.04` each | `0.02` each | Prismatic travel `0.03` each (`0.06` total opening) |
| 2D LiDAR (`lidar_link`) | Cylinder | Radius `0.035`, height `0.04` | `0.2` | On the chassis top at `x = 0.20`, `0.215` above the floor, below the table top (`0.30`) and the boxes (`0.50`). Front `230°` scan coverage (`-115°` to `+115°`), clear of arm column |
| RGB-D camera (`camera_link`) | Box | `0.03` × `0.06` × `0.03` | `0.1` | On the front of the arm column, on the center line, at `x = 0.155` and `0.415` above the floor, facing forward (`+X`), tilted `0.35` rad down |
| IMU (`imu_link`) | Box | Small module | `0.01` | Mounted inside chassis center |
| Red cube (`red_cube`) | Box | `0.04` × `0.04` × `0.04` | `0.05` | Placed on top of the pickup table (center at `z = 0.32`) |
| Pickup table (`table`) | Box | `0.50` × `0.50` × `0.30` (H) | Static | Table top at `z = 0.30` |

## 2. Robot Sketches

### Side Elevation

![Robot side elevation sketch](images/design-side-view.png)

- Wheel radius `0.08 m`, axle spacing `0.30 m`, chassis `0.50 m × 0.15 m`.
- The sketch shows the first plan: camera at `0.60 m` with the 2D LiDAR above it. In `#7` the camera moved to the front of the arm column (`0.415 m`) and the LiDAR to the chassis top (`0.215 m`). Section 1 has the final values.
- Upper arm `L1 = 0.25 m`, forearm `L2 = 0.20 m`, plus wrist and 2-finger gripper.

### Top View

![Robot top view sketch](images/design-top-view.png)

- Chassis footprint `0.50 m × 0.40 m`.
- Four wheels (`R = 0.08 m`, `W = 0.05 m`) with `0.30 m` axle spacing and `0.45 m` wheel track (extending outside the `0.40 m` chassis width).
- **Orientation note for implementation (`#7`, `#9`):** In the URDF (`+X` forward), the `230°` LiDAR scan and the RGB-D camera both face **forward (`+X`)** toward the pickup table and cube so the rear arm column stays outside the LiDAR scan.

## 3. Room Layout

![Room top-view sketch](images/design-room-layout.png)

- `6.0 m × 6.0 m` indoor room with walls, pickup table (`0.30 m` high) holding the `0.04 m` red cube, drop-off zone, home start position, and two box obstacles (`obstacle_1`, `obstacle_2`).
- Coordinates implemented in `src/mm_gazebo/worlds/room.sdf` centered at `(0, 0)` with robot starting at `(0, 0)` facing `+X`.

The sketch shows the first plan. The room in Gazebo is different in two points:

- Home is at the center of the room, `(0, 0)`, not in the bottom-left corner. The robot spawns there (`sim.launch.py`).
- The walls have no door.

The room in Gazebo, seen from above (`+X` to the right, `+Y` up):

![Room in Gazebo, top view](images/room-layout-gazebo.png)

Positions in `room.sdf` (`#6`, `#38`, `#39`). Nav uses home, the table, and the drop-off zone for `places.yaml` (`#12`, `#19`).

| Object | Gazebo model | Center `(x, y)` in m | Size in m | Notes |
|---|---|---|---|---|
| Home | `home_zone` | `(0.0, 0.0)` | `1.3` × `1.3` square | Blue lines on the floor, no collision. The robot spawns here. |
| Pickup table | `table` | `(-1.8, 1.8)` | `0.5` × `0.5` × `0.3` (H) | |
| Red cube | `red_cube` | `(-1.65, 1.8)` | `0.04` cube | On the table, `0.10 m` from the edge on the room side, center at `z = 0.32`. At the table center the arm could not reach it (`#16`) |
| Pickup zone | `pickup_zone` | `(-1.8, 1.8)` | `1.3` × `1.3` square | Yellow lines on the floor, no collision |
| Drop-off zone | `dropoff_zone` | `(1.8, 1.8)` | `1.2` × `1.2` | Green, flat, no collision |
| Obstacle 1 | `obstacle_1` | `(0.0, -1.0)` | `1.6` × `0.6` × `0.5` (H) | `0.45 m` from the robot at home |
| Obstacle 2 | `obstacle_2` | `(1.8, -1.5)` | `0.8` × `0.8` × `0.5` (H) | |

The places that the robot drives to with Nav2 (`#13`, `src/mm_navigation/config/places.yaml`):

| Place | `(x, y)` in m | `yaw` in rad | Why |
|---|---|---|---|
| `home` | `(0.0, 0.0)` | `0.0` | The start position |
| `pickup` | `(-0.8, 1.8)` | `3.1416` | `0.75 m` from the table edge, facing the cube. The camera does the last part (`#19`) |
| `dropoff` | `(1.2, 1.8)` | `0.0` | At the edge of the zone, facing it. The arm puts the cube inside the zone |

The map of the room from slam_toolbox (`#11`, `src/mm_navigation/maps/room.yaml`). The robot started at home, so the map uses the same coordinates as the table above:

![Saved map of the room](images/room-map.png)

## 4. Camera-to-Cube Grasp Distance (`#19`)

![Camera-to-cube geometry sketch](images/design-camera-cube.png)

The sketch shows the first plan (camera at `0.60 m`). These are the values after `#7`:

- Camera height above floor: `0.415 m`, at `x = 0.155` from `base_link`
- Cube center height above floor: `0.30 m (table) + 0.02 m (half cube) = 0.32 m`
- Vertical offset: `h = 0.415 - 0.32 = 0.095 m`
- Cube position at the final stop: `x = 0.45 m` in front of `base_link` (the arm reaches a cube from `0.35` to `0.50 m`). So the horizontal camera-to-cube distance is `d = 0.45 - 0.155 = 0.295 m`.
- **Direct grasp distance (camera to cube, the depth value):** `sqrt(0.295^2 + 0.095^2) = 0.31 m`

**Final value, tuned in Gazebo (`#19`): `GRASP_DISTANCE_M = 0.29`.** The depth image gives the distance along the camera axis to the front face of the cube, not the direct distance to its center. With the robot at `x = 0.45 m` from the cube, the detector publishes `0.29 m`.

## 5. Arm Named Poses (`#14`)

![Arm named pose configurations and joint angle table](images/design-arm-poses.png)

The sketch shows the first plan, and its shoulder signs move the arm backward. These are the final angles in radians, from `src/mm_moveit_config/config/mm_robot.srdf`:

| Joint | `home` | `ready` | `grasp` | `carry` | `place` |
|---|---:|---:|---:|---:|---:|
| `turret_joint` | `0.00` | `0.00` | `0.00` | `0.00` | `0.00` |
| `shoulder_joint` | `0.00` | `0.96` | `1.39` | `0.10` | `1.80` |
| `elbow_joint` | `0.00` | `1.37` | `1.21` | `1.90` | `1.25` |
| `wrist_joint` | `0.00` | `0.81` | `0.55` | `1.00` | `0.10` |
| Gripper state | `closed` | `open` | `open` → `closed` | `closed` | `open` |
| `gripper_link` x from `base_link` (m) | `0.10` | `0.45` | `0.45` | `0.32` | `0.36` |
| `gripper_link` height above the floor (m) | `1.06` | `0.45` | `0.32` | `0.61` | `0.19` |

The arm cannot reach the floor in front of the chassis, so `place` drops the cube from about `0.17 m`. The friction of the fingers is enough to hold the cube (`#16`), so we do not use the DetachableJoint plugin.

> **Sign note for Arm (`@Mandar444`) and MoveIt (`@Aayushhh4518`):** In `src/mm_description/urdf/arm.xacro`, `shoulder_joint`, `elbow_joint`, and `wrist_joint` rotate around `+Y` where positive angles pitch forward (`+X`). When configuring MoveIt named poses in `#14`, verify the `shoulder_joint` sign (`+` vs `-`) in RViz/MoveIt Setup Assistant against the arm's actual forward reach.
