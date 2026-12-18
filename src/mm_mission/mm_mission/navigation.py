"""Drive to a place from places.yaml with Nav2."""

import math
import os
import time

from ament_index_python.packages import get_package_share_directory
from geometry_msgs.msg import PoseStamped
from lifecycle_msgs.srv import GetState
from mm_mission import names
from mm_mission.services import call_service
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy
from rclpy.parameter import Parameter
import yaml

CHECK_AGAIN_S = 1.0


def make_navigator(node_name):
    """Make the Nav2 client in simulation time and wait until Nav2 is active."""
    navigator = BasicNavigator(node_name)
    navigator.set_parameters([Parameter('use_sim_time', value=True)])
    # AMCL gets the start position from nav2_params.yaml, so we only wait for Nav2.
    # We do not use waitUntilNav2Active(), because it can wait forever for a lost answer.
    state = None
    while rclpy.ok() and state != 'active':
        answer = call_service(
            navigator, GetState, '/bt_navigator/get_state', GetState.Request())
        state = answer.current_state.label if answer else None
        if state != 'active':
            time.sleep(CHECK_AGAIN_S)
    return navigator


def load_pose(navigator, place):
    """Return the pose of one place from places.yaml."""
    path = os.path.join(
        get_package_share_directory('mm_navigation'), 'config', 'places.yaml')
    with open(path) as file:
        place_data = yaml.safe_load(file)[place]

    pose = PoseStamped()
    pose.header.frame_id = names.MAP_FRAME
    pose.header.stamp = navigator.get_clock().now().to_msg()
    pose.pose.position.x = place_data['x']
    pose.pose.position.y = place_data['y']
    pose.pose.orientation.z = math.sin(place_data['yaw'] / 2)
    pose.pose.orientation.w = math.cos(place_data['yaw'] / 2)
    return pose


def go_to(navigator, place):
    """Drive to 'home', 'pickup' or 'dropoff'. Return True when the robot arrives."""
    logger = navigator.get_logger()
    logger.info(f'Driving to {place}')
    navigator.goToPose(load_pose(navigator, place))
    while not navigator.isTaskComplete():
        pass  # isTaskComplete waits 0.1 s each time

    if navigator.getResult() != TaskResult.SUCCEEDED:
        logger.error(f'Nav2 did not reach {place}')
        return False
    logger.info(f'Arrived at {place}')
    return True
