"""Standalone test node to run pick() and place() with MoveItPy.

Put the robot at the grasp distance in front of the cube first.
"""

import time

from mm_mission.approach import back_away
from mm_mission.arm import end_program, make_robot, pick, place
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter

NODE_NAME = 'pick_place_test'
HOLD_BEFORE_PLACE_S = 2.0


def run_test(robot, base):
    """Pick up the cube, hold it, back away and put it down."""
    logger = rclpy.logging.get_logger(NODE_NAME)
    if not pick(robot):
        logger.error('pick() failed')
        return False

    logger.info(f'Holding the cube for {HOLD_BEFORE_PLACE_S} s')
    time.sleep(HOLD_BEFORE_PLACE_S)

    # The arm needs free space in front of the robot to put the cube down.
    if not back_away(base):
        logger.error('back_away() failed')
        return False

    if not place(robot):
        logger.error('place() failed')
        return False

    logger.info('Pick and place test finished')
    return True


def main(args=None):
    """Run the test once."""
    rclpy.init(args=args)
    robot = make_robot(NODE_NAME)
    base = Node('pick_place_base', parameter_overrides=[Parameter('use_sim_time', value=True)])
    end_program(run_test(robot, base))


if __name__ == '__main__':
    main()
