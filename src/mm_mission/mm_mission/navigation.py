"""Drive to a place from places.yaml with Nav2."""

import math
import os
import time

from ament_index_python.packages import get_package_share_directory
from geometry_msgs.msg import PoseStamped
from mm_mission import names
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from rclpy.parameter import Parameter
import yaml

# If the navigator asks Nav2 for its state before ROS discovery is complete, the answer can get
# lost and the navigator waits forever.
DISCOVERY_WAIT_S = 3.0


def make_navigator(node_name):
    """Make the Nav2 client in simulation time and wait until Nav2 is active."""
    navigator = BasicNavigator(node_name)
    navigator.set_parameters([Parameter('use_sim_time', value=True)])
    time.sleep(DISCOVERY_WAIT_S)
    # AMCL gets the start position from nav2_params.yaml, so we only wait for Nav2.
    navigator.waitUntilNav2Active(localizer='bt_navigator')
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
