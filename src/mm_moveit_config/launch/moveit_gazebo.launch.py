# Start MoveIt for the arm in Gazebo, with simulation time (#15).
# Start the simulation first: ros2 launch mm_gazebo sim.launch.py
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node, SetParameter
from moveit_configs_utils import MoveItConfigsBuilder
from moveit_configs_utils.launches import generate_move_group_launch


def generate_launch_description():
    moveit_config = (
        MoveItConfigsBuilder('mm_robot', package_name='mm_moveit_config')
        .robot_description(mappings={'use_mock_hardware': 'false'})
        .to_moveit_configs()
    )
    default_rviz = os.path.join(
        get_package_share_directory('mm_moveit_config'), 'config', 'moveit.rviz')

    return LaunchDescription([
        DeclareLaunchArgument('rviz_config', default_value=default_rviz),
        # This applies to every node below.
        SetParameter(name='use_sim_time', value=True),
        *generate_move_group_launch(moveit_config).entities,
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', LaunchConfiguration('rviz_config')],
            parameters=[
                moveit_config.robot_description,
                moveit_config.robot_description_semantic,
                moveit_config.robot_description_kinematics,
                moveit_config.planning_pipelines,
                moveit_config.joint_limits,
            ],
        ),
    ])
