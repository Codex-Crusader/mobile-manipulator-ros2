"""Standalone test node to run pick() and place() with MoveItPy."""

import time

from mm_mission.arm import pick, place
from moveit.planning import MoveItPy
import rclpy

NODE_NAME = 'pick_place_test'
HOLD_BEFORE_PLACE_S = 2.0


def main(args=None):
    """Run one pick-and-place cycle using named poses."""
    rclpy.init(args=args)
    logger = rclpy.logging.get_logger(NODE_NAME)

    robot = MoveItPy(node_name=NODE_NAME)
    logger.info('Starting pick and place test')

    try:
        if not pick(robot):
            logger.error('pick() failed; stopping test')
            return

        logger.info(f'Holding cube for {HOLD_BEFORE_PLACE_S} s before place')
        time.sleep(HOLD_BEFORE_PLACE_S)

        if not place(robot):
            logger.error('place() failed')
            return

        logger.info('Pick and place test finished successfully')
    finally:
        rclpy.shutdown()


if __name__ == '__main__':
    main()
