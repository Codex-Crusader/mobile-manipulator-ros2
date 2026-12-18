# Naming and file rules

Six people, and maybe their AI agents, write code at the same time. Two problems break a team project like this:

- Two people use different names for the same thing, so the parts do not connect.
- Two people change the same file, so git shows a conflict.

These rules prevent both. Section 4 of [PLAN.md](PLAN.md) has the shared ROS names (frames, joints, topics, controllers, poses). This file adds the rest. The same names are also in code, so you can use them before the other parts exist: see section 6. If an issue and this file disagree, this file wins. If you need a name that is not here, add it to this file in your pull request, and your buddy checks it.

## 1. Who owns which file

Only the owner changes a file. If you need a change in someone else's file, write in their issue.

| Role | Owns these files (all in `src/`) |
|---|---|
| Lead | `mm_mission/test/test_names.py`, `mm_mission/launch/bringup.launch.py`, `mm_mission/mm_mission/mission.py`, `mm_description/launch/display.launch.py`, `mm_description/urdf/gazebo_drive.xacro`, `mm_gazebo/launch/sim.launch.py`, `mm_gazebo/config/bridge.yaml`, every `package.xml` and `CMakeLists.txt`, `README.md` in `src/` and in each package |
| Chassis | `mm_description/urdf/robot.urdf.xacro`, `mm_description/urdf/chassis.xacro`, `mm_description/urdf/inertia.xacro`, `mm_description/rviz/`, `docs/design.md`, the report |
| Arm | `mm_description/urdf/arm.xacro`, `mm_description/urdf/arm_test.urdf.xacro`, `mm_description/urdf/ros2_control.xacro`, `mm_description/config/controllers.yaml` |
| Sim | `mm_gazebo/worlds/room.sdf`, `mm_gazebo/launch/world.launch.py`, `mm_description/urdf/sensors.xacro`, `mm_mission/mm_mission/cube_detector.py` |
| Nav | everything in `mm_navigation/`, `mm_mission/mm_mission/navigation.py`, `mm_mission/mm_mission/approach.py`, `mm_mission/mm_mission/go_to_places.py`, `mm_mission/mm_mission/approach_test.py` |
| MoveIt | everything in `mm_moveit_config/`, `mm_mission/mm_mission/arm.py`, `mm_mission/mm_mission/pick_place_test.py`, `mm_mission/launch/pick_place_test.launch.py`, `scripts/check_env.sh` and `docs/moveit_guide.md` (not in `src/`) |

### Shared files

Six files get small changes from several people. In these files, you add only your own lines and never edit or move someone else's lines. Run `git pull` just before you change them.

| File | Who adds what |
|---|---|
| `mm_description/urdf/robot.urdf.xacro` | Lead, Sim, and Arm each add one `<xacro:include>` line for their own Xacro file |
| `mm_gazebo/launch/sim.launch.py` | Arm adds the controller spawners in #10 |
| `mm_gazebo/config/bridge.yaml` | Sim adds the sensor topics in #9. Arm adds the DetachableJoint topics in #16 if needed |
| `mm_mission/setup.py` | Each owner adds their own entry points, one per line, in alphabetical order |
| `mm_mission/mm_mission/names.py` | Anyone adds a new name, in the same pull request that adds it to the docs. Never rename or remove a name |
| `mm_description/urdf/dimensions.xacro` | Chassis sets the values in #3 and #4. Anyone else adds a new size only after Chassis agrees in the issue |

The Gazebo world is in `world.launch.py` (Sim). `sim.launch.py` (Lead) includes it, then spawns the robot and starts the bridge.

## 2. Python

| Thing | Style | Example |
|---|---|---|
| File (module) | lowercase with underscores | `cube_detector.py` |
| Function, variable, argument | lowercase with underscores | `approach_cube`, `cube_distance` |
| Class | words joined, each starting with a capital | `CubeDetector` |
| Constant | capitals with underscores, at the top of the file, with the unit at the end | `GRASP_DISTANCE_M = 0.35`, `TURN_GAIN = 0.002` |
| ROS node name | lowercase with underscores, the same as the file | `cube_detector` |

Unit endings for constants: `_M` (meters), `_RAD` (radians), `_S` (seconds), `_PX` (pixels), `_M_S` (meters per second), `_RAD_S` (radians per second).

Other Python rules:

- No global variables, only constants.
- Log with `node.get_logger().info(...)`, not `print`, in nodes.
- Read the tuning numbers (speeds, distances, HSV ranges) from constants at the top of the file, never from numbers in the middle of the code.

### The helper functions

The mission node (#21) calls these functions. Use exactly these names and arguments, so the Lead can connect them without changing your code.

| File | Function | Returns |
|---|---|---|
| `services.py` | `call_service(node, service_type, name, request)`: calls a service and repeats the call until there is an answer | the answer |
| `navigation.py` | `make_navigator(node_name)`: makes the `BasicNavigator` in simulation time and waits until Nav2 is active | a `BasicNavigator` |
| `navigation.py` | `go_to(navigator, place)`: `navigator` is a `BasicNavigator`, `place` is `'home'`, `'pickup'`, or `'dropoff'` | `True` when the robot arrives, `False` if Nav2 fails |
| `approach.py` | `approach_cube(node)`: `node` is any rclpy node. The function makes its own subscriber and publisher on it | `True` when the cube is centered at the grasp distance, `False` if it cannot find the cube |
| `approach.py` | `back_away(node, distance=0.35)`: drives straight back from the table, so that Nav2 and the arm have space | `True` when the robot moved back by `distance` |
| `arm.py` | `make_robot(node_name)`: makes the `MoveItPy` object in simulation time | a `MoveItPy` object |
| `arm.py` | `pick(robot)` and `place(robot)`: `robot` is a `MoveItPy` object | `True` when all the steps work, `False` at the first failed step |
| `arm.py` | `end_program(success)`: ends the program with exit code 0 or 1. MoveItPy crashes at a normal exit | nothing |

## 3. ROS, Xacro, and Gazebo names

All names use lowercase with underscores. All values use meters, kilograms, seconds, and radians.

| Thing | Rule | Example |
|---|---|---|
| Package | `mm_` and the area | `mm_navigation` |
| Link | ends with `_link`, except `base_footprint` | `upper_arm_link` |
| Joint | ends with `_joint` | `elbow_joint` |
| Xacro property | starts with its part name | `chassis_length`, `wheel_radius`, `arm_upper_length`, `lidar_height` |
| Xacro macro | what it makes | `box_inertia`, `cylinder_inertia`, `arm` |
| Topic | starts with `/`. New topics go in the table in PLAN.md section 4 | `/cube/detection` |
| Parameter and launch argument | lowercase with underscores. Use the standard names `use_sim_time`, `map`, `params_file`, `world` | `use_sim_time:=true` |
| Launch file | ends with `.launch.py` | `navigation.launch.py` |
| Configuration file | `.yaml`, named after what it sets | `nav2_params.yaml`, `places.yaml` |

Gazebo model names, which the DetachableJoint plugin and the spawner need:

| Model | Name |
|---|---|
| The robot | `mm_robot` |
| The cube | `red_cube` |
| The table | `table` |
| The drop-off zone | `dropoff_zone` |
| The world | `room` |

`places.yaml` has this form:

```yaml
home:    {x: 0.0, y: 0.0, yaw: 0.0}
pickup:  {x: 0.0, y: 0.0, yaw: 0.0}
dropoff: {x: 0.0, y: 0.0, yaw: 0.0}
```

## 4. Git

| Thing | Rule | Example |
|---|---|---|
| Branch | issue number, then a few lowercase words with hyphens | `12-nav2-on-saved-map` |
| Commit message | starts with a verb, says what the change does | `Add Nav2 parameters for the saved map` |
| Pull request title | the issue title | `Navigate on the saved map with Nav2` |

## 5. If you use an AI agent

An agent does not know these rules unless you tell it. Paste this at the start of every chat with the agent, and change the role and the issue:

```text
I work in the repository mobile-manipulator-ros2. My role is Nav and my issue is #12.
Before you write code, read docs/NAMING.md, section 4 of docs/PLAN.md, and the issue text.
Use only the names in those files. In Python, import names from mm_mission/names.py.
In Xacro, use the sizes in mm_description/urdf/dimensions.xacro.
Change only the files that my role owns in docs/NAMING.md, and in the shared files add only my own lines. If you need a new name or a change in
another role's file, stop and tell me. Keep the code simple, at the level of a ROS 2 tutorial.
```

Then:

- Read every line the agent writes. In the viva, you explain your code, not the agent.
- Build and test it yourself before you open the pull request.
- Do not let the agent commit `build/`, `install/`, or `log/`, or change files outside your role.

## 6. Work before the code you need exists

The agreed names are in two files. Use them, and never type a shared name or size yourself. Then your code connects to the other parts on the day that they are merged.

| File | What it has | How you use it |
|---|---|---|
| `mm_mission/mm_mission/names.py` | Every name in section 4 of PLAN.md and in section 3 of this file: frames, joints, controllers, poses, topics, places, and Gazebo models | `from mm_mission import names`, then `names.CUBE_DETECTION_TOPIC` |
| `mm_description/urdf/dimensions.xacro` | The sizes of the robot: `chassis_length`, `chassis_width`, `chassis_height`, `chassis_mass`, `chassis_z`, `wheel_radius`, `wheel_width`, `wheel_mass`, `wheel_base`, `wheel_separation`, `column_size`, `column_height`, `column_mass`, `column_x`, `cube_size`, `table_height` | `<xacro:include filename="dimensions.xacro"/>`, then `${wheel_radius}` |

`base_link` is at the center of the chassis box. So the chassis top is at `${chassis_height / 2}` above `base_link`, and the top of the arm column is at `${chassis_height / 2 + column_height}`.

The values in `dimensions.xacro` can change when issue #3 closes. The names never change. `chassis.xacro` uses these properties and does not define them again, because Xacro silently keeps the last value of a property that is defined twice. The sensor sizes and positions (`lidar_*`, `camera_*`, `imu_*`) belong to Sim in `sensors.xacro`.

If a part that you need is not ready, use a stand-in:

- A topic that nobody publishes yet: publish it by hand. For example, `ros2 topic pub /cube/detection geometry_msgs/msg/Point "{x: 20.0, y: 0.0, z: 0.6}"`.
- A helper function from section 2 that is not written yet: write a stub with the same name and arguments in your test script, and return `True`.
- A link that does not exist yet: attach your part to `base_link`, at the position from `dimensions.xacro`.

Write each stand-in in your pull request, so that your buddy knows what to test again later.

To add a name, add it to the docs and to `names.py` in the same pull request. The test `mm_mission/test/test_names.py` fails if a name in `names.py` is missing from the docs. Run it with `cd src/mm_mission && python3 -m pytest test`.
