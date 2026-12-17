# Start the room in Gazebo, spawn the robot at home, and connect Gazebo and ROS.
# Drive with: ros2 run teleop_twist_keyboard teleop_twist_keyboard
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, RegisterEventHandler
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    gazebo = get_package_share_directory('mm_gazebo')
    model = os.path.join(get_package_share_directory('mm_description'), 'urdf', 'robot.urdf.xacro')

    # value_type=str stops ROS from reading the URDF text as YAML.
    robot_description = ParameterValue(Command(['xacro ', model]), value_type=str)

    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=['-topic', 'robot_description', '-name', 'mm_robot', '-x', '-1.8', '-y', '-1.8', '-z', '0.02','-Y','1.5708'],
        parameters=[{'use_sim_time': True}],
    )

    # Arm controllers (#10). Start them after the robot exists in Gazebo.
    spawn_controllers = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster', 'arm_controller', 'gripper_controller'],
        parameters=[{'use_sim_time': True}],
    )

    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(gazebo, 'launch', 'world.launch.py')),
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_description, 'use_sim_time': True}],
        ),
        # Home is 0, 0, facing +x. The small z lift stops the wheels from starting inside the floor.
        spawn_robot,
        RegisterEventHandler(OnProcessExit(target_action=spawn_robot, on_exit=[spawn_controllers])),
        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            parameters=[{'config_file': os.path.join(gazebo, 'config', 'bridge.yaml'), 'use_sim_time': True}],
        ),
    ])
