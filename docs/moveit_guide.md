# MoveIt & Gazebo Quick Reference

## Live Controllers
When the simulation is running, verify these three controllers are active:

    ros2 control list_controllers

- `joint_state_broadcaster`
- `arm_controller`
- `gripper_controller`

## Named Poses (RViz MotionPlanning)
Select the planning group and goal state, then click **Plan & Execute**:

- **arm:** `home`, `ready`, `grasp`, `carry`, `place`
- **gripper:** `open`, `closed`

## Launching Side by Side (WSL2)
On WSL2, set these environment variables in both terminals. Do not set them on Linux: on a laptop with an NVIDIA card, `LIBGL_ALWAYS_SOFTWARE=1` can crash Gazebo.

    export GZ_IP=127.0.0.1
    export GZ_PARTITION=local
    export LIBGL_ALWAYS_SOFTWARE=1
    export QT_QPA_PLATFORM=xcb

Terminal 1 (Gazebo simulation):

    source ~/mobile-manipulator-ros2/install/setup.bash
    ros2 launch mm_gazebo sim.launch.py

Terminal 2 (MoveIt + RViz):

    source ~/mobile-manipulator-ros2/install/setup.bash
    ros2 launch mm_moveit_config moveit_gazebo.launch.py
