"""MoveIt helpers to pick up and place the red cube using named poses."""

import os
import sys
import time

from mm_mission import names
from moveit.planning import MoveItPy, PlanRequestParameters
from moveit_configs_utils import MoveItConfigsBuilder
from rcl_interfaces.srv import SetParameters
import rclpy
from rclpy.parameter import Parameter

LOGGER_NAME = 'arm'
STEP_PAUSE_S = 0.5
# Time for a new MoveItPy to get the clock, the joint states and the two controllers.
START_WAIT_S = 4.0
# PTP of the Pilz planner moves all joints in a straight line from pose to pose. The path is
# the same every time, so the gripper comes down on the cube from above. PTP does not work for
# the gripper group, because it has no IK solver, so the gripper uses OMPL.
PLANNERS = {
    names.ARM_GROUP: ('pilz_industrial_motion_planner', 'PTP'),
    names.GRIPPER_GROUP: ('ompl', 'RRTConnectkConfigDefault'),
}
SPEED_SCALING = 0.5


def use_simulation_time(node_name):
    """Switch a running MoveItPy node to simulation time.

    With use_sim_time in the start parameters, MoveItPy crashed in 7 of 10 starts
    ("parameter 'qos_overrides./clock...' could not be set").
    """
    node = rclpy.create_node('simulation_time_setter')
    client = node.create_client(SetParameters, f'/{node_name}/set_parameters')
    client.wait_for_service()
    parameter = Parameter('use_sim_time', value=True).to_parameter_msg()
    future = client.call_async(SetParameters.Request(parameters=[parameter]))
    rclpy.spin_until_future_complete(node, future)
    node.destroy_node()
    time.sleep(START_WAIT_S)


def make_robot(node_name):
    """Return a MoveItPy object for the arm in Gazebo, with all the MoveIt parameters."""
    pipelines = [pipeline for pipeline, _ in PLANNERS.values()]
    config = (
        MoveItConfigsBuilder('mm_robot', package_name='mm_moveit_config')
        .robot_description(mappings={'use_mock_hardware': 'false'})
        .planning_pipelines(pipelines=pipelines)
        .to_moveit_configs()
        .to_dict()
    )
    config.update({
        'planning_scene_monitor_options': {
            'name': 'planning_scene_monitor',
            'robot_description': 'robot_description',
            'joint_state_topic': names.JOINT_STATES_TOPIC,
            'attached_collision_object_topic': '/moveit_cpp/planning_scene_monitor',
            'publish_planning_scene_topic': '/moveit_cpp/publish_planning_scene',
            'monitored_planning_scene_topic': '/moveit_cpp/monitored_planning_scene',
            'wait_for_initial_state_timeout': 0.0,
        },
        'planning_pipelines': {'pipeline_names': pipelines},
        **{group: {'plan_request_params': {
            'planning_attempts': 1,
            'planning_pipeline': pipeline,
            'planner_id': planner,
            'max_velocity_scaling_factor': SPEED_SCALING,
            'max_acceleration_scaling_factor': SPEED_SCALING,
            'planning_time': 2.0,
        }} for group, (pipeline, planner) in PLANNERS.items()},
    })
    robot = MoveItPy(node_name=node_name, config_dict=config)
    use_simulation_time(node_name)
    return robot


def end_program(success):
    """End the program with exit code 0 or 1.

    MoveItPy in ROS 2 Jazzy crashes when Python deletes it at the normal exit. The crash
    changes the exit code, so this function ends the process without that step.
    """
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(0 if success else 1)


def move_to_pose(robot, group_name, pose_name):
    """Plan and execute one named pose for a MoveIt planning group."""
    logger = rclpy.logging.get_logger(LOGGER_NAME)
    component = robot.get_planning_component(group_name)
    if component is None:
        logger.error(f'Planning group not found: {group_name}')
        return False

    component.set_start_state_to_current_state()
    component.set_goal_state(configuration_name=pose_name)

    logger.info(f'Planning {group_name} -> {pose_name}')
    plan_result = component.plan(PlanRequestParameters(robot, group_name))
    if not plan_result:
        logger.error(f'Planning failed at step: {group_name} -> {pose_name}')
        return False

    logger.info(f'Executing {group_name} -> {pose_name}')
    exec_result = robot.execute(plan_result.trajectory, controllers=[])
    if not exec_result:
        logger.error(f'Execution failed at step: {group_name} -> {pose_name}')
        return False

    time.sleep(STEP_PAUSE_S)
    return True


def pick(robot):
    """Open gripper, move ready -> grasp, close gripper, then carry."""
    steps = [
        (names.GRIPPER_GROUP, names.GRIPPER_OPEN),
        (names.ARM_GROUP, names.ARM_READY),
        (names.ARM_GROUP, names.ARM_GRASP),
        (names.GRIPPER_GROUP, names.GRIPPER_CLOSED),
        # If #16 uses Gazebo DetachableJoint, trigger attach here.
        (names.ARM_GROUP, names.ARM_CARRY),
    ]
    for group_name, pose_name in steps:
        if not move_to_pose(robot, group_name, pose_name):
            return False
    return True


def place(robot):
    """Move to place pose, open gripper to release, then return home."""
    steps = [
        (names.ARM_GROUP, names.ARM_PLACE),
        (names.GRIPPER_GROUP, names.GRIPPER_OPEN),
        # If #16 uses Gazebo DetachableJoint, trigger detach here.
        (names.ARM_GROUP, names.ARM_HOME),
    ]
    for group_name, pose_name in steps:
        if not move_to_pose(robot, group_name, pose_name):
            return False
    return True
