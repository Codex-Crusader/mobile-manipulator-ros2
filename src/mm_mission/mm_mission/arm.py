"""MoveIt helpers to pick up and place the red cube using named poses."""

import time

from mm_mission import names
import rclpy

LOGGER_NAME = 'arm'
STEP_PAUSE_S = 0.5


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
    plan_result = component.plan()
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
