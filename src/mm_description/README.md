# mm_description: the robot model

This package describes the robot: its shape, its weight, its joints, and its sensors. Gazebo, RViz, MoveIt, and Nav2 all use this one model, so all parts of the project see the same robot.

The model files use Xacro. Xacro is XML with variables, so we write each size only once.

## Where the files are

```text
mm_description/
├── config/
│   └── controllers.yaml
├── launch/
│   └── display.launch.py
├── rviz/
│   ├── display.rviz
│   └── sensors.rviz
├── urdf/
│   ├── robot.urdf.xacro
│   ├── dimensions.xacro
│   ├── inertia.xacro
│   ├── chassis.xacro
│   ├── arm.xacro
│   ├── sensors.xacro
│   ├── gazebo_drive.xacro
│   ├── ros2_control.xacro
│   └── arm_test.urdf.xacro
├── CMakeLists.txt
└── package.xml
```

## urdf: the parts of the robot

| File | What it does for the project |
|---|---|
| [robot.urdf.xacro](urdf/robot.urdf.xacro) | The main file. It puts all the other parts together. It also sets the positions of the camera, the LiDAR, and the IMU. Start here. |
| [dimensions.xacro](urdf/dimensions.xacro) | The sizes and weights of the chassis, the wheels, and the arm column. Change a size here, and every part changes with it. |
| [inertia.xacro](urdf/inertia.xacro) | Calculates the inertia of a box and of a cylinder. Gazebo needs the inertia to move the robot correctly. |
| [chassis.xacro](urdf/chassis.xacro) | The body, the four wheels, and the column below the arm. |
| [arm.xacro](urdf/arm.xacro) | The arm with four joints (turret, shoulder, elbow, wrist) and the gripper with two fingers. It also sets the limits of each joint. |
| [sensors.xacro](urdf/sensors.xacro) | Makes the sensors work in Gazebo: the LiDAR for driving, the RGB-D camera for the cube, and the IMU. |
| [gazebo_drive.xacro](urdf/gazebo_drive.xacro) | Turns the wheels in Gazebo when a speed command arrives, and publishes the odometry. It also sets the wheel friction. |
| [ros2_control.xacro](urdf/ros2_control.xacro) | Connects the arm and gripper joints to the controllers. It can also use fake joints, to test MoveIt without Gazebo. |
| [arm_test.urdf.xacro](urdf/arm_test.urdf.xacro) | The arm alone on a small base. We used it to test the arm before the chassis was ready. |

Two values are important when the robot turns:

- **Sideways friction 0.1:** the four wheels cannot steer, so they must slide sideways in a turn. With more friction, the robot turned only 132 of 183 degrees.
- **Wheel separation times 1.11:** wheels that slide turn the robot less. This factor makes the odometry match the real turn in Gazebo.

## config: the arm controllers

| File | What it does for the project |
|---|---|
| [controllers.yaml](config/controllers.yaml) | Sets up three controllers. `arm_controller` moves the four arm joints. `gripper_controller` moves the two fingers. `joint_state_broadcaster` publishes the joint positions. |

## launch: look at the model

| File | What it does for the project |
|---|---|
| [display.launch.py](launch/display.launch.py) | Shows a model in RViz with sliders for the joints. Use it to check a change without Gazebo. |

## rviz: saved window layouts

No launch file loads these layouts. In RViz, open them with "File", then "Open Config".

| File | What it does for the project |
|---|---|
| [display.rviz](rviz/display.rviz) | Shows the robot model and its frames. |
| [sensors.rviz](rviz/sensors.rviz) | Shows the robot model, the LiDAR points, and the camera image. Use it when the simulation runs. |

## Try it

```bash
ros2 launch mm_description display.launch.py model:=$(ros2 pkg prefix mm_description)/share/mm_description/urdf/robot.urdf.xacro
```
