"""Turn to the cube and drive to the grasp distance with the camera."""

import math

from geometry_msgs.msg import Point, Twist
from mm_mission import names
from nav_msgs.msg import Odometry
import rclpy

# Depth of the cube front face when the cube center is 0.45 m in front of base_link.
GRASP_DISTANCE_M = 0.29
CENTER_TOLERANCE_PX = 20
LOST_AFTER_S = 1.0
LOOP_S = 0.1

SEARCH_SPEED_RAD_S = 0.4
MAX_TURN_RAD_S = 0.4
TURN_GAIN = 0.002
MAX_SPEED_M_S = 0.1
MIN_SPEED_M_S = 0.02
SPEED_GAIN = 0.6


def wait_for_clock(node):
    """Wait for a new /clock message.

    Simulation time is 0 before the first message, and it is old after a step that did not
    spin this node, for example pick().
    """
    old_time = node.get_clock().now()
    while rclpy.ok() and node.get_clock().now() == old_time:
        rclpy.spin_once(node, timeout_sec=LOOP_S)


def now_s(node):
    """Return the time of the node clock in seconds."""
    return node.get_clock().now().nanoseconds / 1e9


def drive(publisher, speed=0.0, turn=0.0):
    """Publish one speed command. Without arguments the robot stops."""
    twist = Twist()
    twist.linear.x = speed
    twist.angular.z = turn
    publisher.publish(twist)


def approach_cube(node):
    """Return True when the cube is centered at the grasp distance, False if there is no cube."""
    logger = node.get_logger()
    seen = {'cube': None, 'time': -LOST_AFTER_S}

    def on_cube(msg):
        seen['cube'] = msg
        seen['time'] = now_s(node)

    subscriber = node.create_subscription(Point, names.CUBE_DETECTION_TOPIC, on_cube, 10)
    publisher = node.create_publisher(Twist, names.CMD_VEL_TOPIC, 10)
    wait_for_clock(node)
    start_s = now_s(node)
    arrived = False

    while rclpy.ok():
        rclpy.spin_once(node, timeout_sec=LOOP_S)
        now = now_s(node)

        if seen['cube'] is None or now - seen['time'] > LOST_AFTER_S:
            # No cube: wait one second, then turn on the spot for one full turn.
            search_s = now - max(start_s, seen['time']) - LOST_AFTER_S
            if search_s > 2 * math.pi / SEARCH_SPEED_RAD_S:
                logger.error('Cube not found after one full turn')
                break
            drive(publisher, turn=SEARCH_SPEED_RAD_S if search_s > 0 else 0.0)
            continue

        offset_px = seen['cube'].x
        distance_left = seen['cube'].z - GRASP_DISTANCE_M
        turn = max(-MAX_TURN_RAD_S, min(MAX_TURN_RAD_S, -TURN_GAIN * offset_px))
        if abs(offset_px) > CENTER_TOLERANCE_PX:
            drive(publisher, turn=turn)
        elif distance_left > 0.0:
            # Slow down near the cube, so the robot stops at the right distance.
            speed = max(MIN_SPEED_M_S, min(MAX_SPEED_M_S, SPEED_GAIN * distance_left))
            drive(publisher, speed=speed, turn=turn)
        else:
            logger.info(f'At the cube: {offset_px:.0f} px, {seen["cube"].z:.3f} m')
            arrived = True
            break

    drive(publisher)
    node.destroy_subscription(subscriber)
    return arrived


def back_away(node, distance=0.35):
    """Drive straight back from the table, so Nav2 has space to start. Return True when done."""
    positions = []
    subscriber = node.create_subscription(
        Odometry, names.ODOM_TOPIC, lambda msg: positions.append(msg.pose.pose.position), 10)
    publisher = node.create_publisher(Twist, names.CMD_VEL_TOPIC, 10)
    wait_for_clock(node)
    start_s = now_s(node)
    done = False

    while rclpy.ok() and now_s(node) - start_s < 3 * distance / MAX_SPEED_M_S:
        rclpy.spin_once(node, timeout_sec=LOOP_S)
        if not positions:
            continue
        moved = math.hypot(positions[-1].x - positions[0].x, positions[-1].y - positions[0].y)
        if moved >= distance:
            done = True
            break
        drive(publisher, speed=-MAX_SPEED_M_S)

    drive(publisher)
    node.destroy_subscription(subscriber)
    return done
