# Start the whole system: Gazebo, the robot, Nav2, MoveIt, RViz and the cube detector.
# Then run the task: ros2 run mm_mission mission
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

# Nav2 and MoveIt need the clock, /scan, /odom and the arm controllers from Gazebo.
WAIT_FOR_GAZEBO_S = 10.0


def include(package, launch_file, **arguments):
    """Include one launch file of our packages."""
    path = os.path.join(get_package_share_directory(package), 'launch', launch_file)
    return IncludeLaunchDescription(
        PythonLaunchDescriptionSource(path), launch_arguments=arguments.items())


def generate_launch_description():
    rviz_config = os.path.join(
        get_package_share_directory('mm_mission'), 'rviz', 'bringup.rviz')

    return LaunchDescription([
        include('mm_gazebo', 'sim.launch.py'),
        TimerAction(period=WAIT_FOR_GAZEBO_S, actions=[
            include('mm_navigation', 'navigation.launch.py', use_sim_time='true'),
            include('mm_moveit_config', 'moveit_gazebo.launch.py', rviz_config=rviz_config),
            Node(
                package='mm_mission',
                executable='cube_detector',
                parameters=[{'use_sim_time': True}],
            ),
        ]),
    ])
