"""Run pick() and place() once. Put the robot at the grasp distance in front of the cube first."""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """Start the test. make_robot() in arm.py sets the MoveIt parameters."""
    return LaunchDescription([
        Node(package='mm_mission', executable='pick_place_test', output='screen'),
    ])
