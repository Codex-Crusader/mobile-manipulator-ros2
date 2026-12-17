"""Launch pick_place_test with MoveItPy parameters and simulation time."""

from launch import LaunchDescription
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder


def generate_launch_description():
    """Build launch description for the standalone pick and place test."""
    moveit_config = (
        MoveItConfigsBuilder('mm_robot', package_name='mm_moveit_config')
        .planning_pipelines(pipelines=['ompl'])
        .to_moveit_configs()
    )

    moveit_py_params = {
        'planning_scene_monitor_options': {
            'name': 'planning_scene_monitor',
            'robot_description': 'robot_description',
            'joint_state_topic': '/joint_states',
            'attached_collision_object_topic': '/moveit_cpp/planning_scene_monitor',
            'publish_planning_scene_topic': '/moveit_cpp/publish_planning_scene',
            'monitored_planning_scene_topic': '/moveit_cpp/monitored_planning_scene',
            'wait_for_initial_state_timeout': 10.0,
        },
        'planning_pipelines': {
            'pipeline_names': ['ompl'],
        },
        'plan_request_params': {
            'planning_attempts': 3,
            'planning_pipeline': 'ompl',
            'planner_id': 'RRTConnectkConfigDefault',
            'max_velocity_scaling_factor': 0.5,
            'max_acceleration_scaling_factor': 0.5,
            'planning_time': 2.0,
        },
    }

    test_node = Node(
        package='mm_mission',
        executable='pick_place_test',
        output='screen',
        parameters=[
            moveit_config.to_dict(),
            moveit_py_params,
            {'use_sim_time': True},
        ],
    )

    return LaunchDescription([test_node])
