from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    nav2_bringup_launch = PathJoinSubstitution([
        FindPackageShare('nav2_bringup'),
        'launch',
        'bringup_launch.py'
    ])

    map_file = PathJoinSubstitution([
        FindPackageShare('mm_navigation'),
        'maps',
        'room.yaml'
    ])

    params_file = PathJoinSubstitution([
        FindPackageShare('mm_navigation'),
        'config',
        'nav2_params.yaml'
    ])

    return LaunchDescription([

        DeclareLaunchArgument(
            'use_sim_time',
            default_value='true',
            description='Use Gazebo simulation clock'
        ),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(nav2_bringup_launch),

            launch_arguments={
                'map': map_file,
                'params_file': params_file,
                'use_sim_time': LaunchConfiguration('use_sim_time'),
                'autostart': 'true',
            }.items()
        ),

    ])
