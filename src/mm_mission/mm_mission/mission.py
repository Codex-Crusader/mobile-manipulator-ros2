"""The full task: fetch the red cube from the table and bring it to the drop-off zone.

Start the system first: ros2 launch mm_mission bringup.launch.py
"""

from mm_mission import names
from mm_mission.approach import approach_cube, back_away
from mm_mission.arm import end_program, make_robot, pick, place
from mm_mission.navigation import go_to, make_navigator
import rclpy

# The robot turns around a point in front of its center, so its body swings up to 0.6 m forward.
# It must move back from the cube before it turns, or it pushes the cube away.
CUBE_CLEARANCE_M = 0.5


def run_steps(node, steps):
    """Run the steps in order. Stop at the first step that returns False.

    Each step stops the wheels itself before it returns.
    """
    logger = node.get_logger()
    for number, (name, step) in enumerate(steps, start=1):
        logger.info(f'Step {number}/{len(steps)} start: {name}')
        if not step():
            logger.error(f'Step {number}/{len(steps)} FAILED: {name}. The mission ends here.')
            return False
        logger.info(f'Step {number}/{len(steps)} done: {name}')
    logger.info('Mission complete')
    return True


def main(args=None):
    """Connect to Nav2 and MoveIt, then do the task once."""
    rclpy.init(args=args)
    # The navigator is also a ROS node, so the approach uses it too.
    navigator = make_navigator('mission')
    robot = make_robot('mission_arm')

    steps = [
        ('drive to the pickup table', lambda: go_to(navigator, names.PLACE_PICKUP)),
        ('approach the cube', lambda: approach_cube(navigator)),
        ('pick up the cube', lambda: pick(robot)),
        ('back away from the table', lambda: back_away(navigator)),
        ('drive to the drop-off zone', lambda: go_to(navigator, names.PLACE_DROPOFF)),
        ('put down the cube', lambda: place(robot)),
        ('back away from the cube', lambda: back_away(navigator, CUBE_CLEARANCE_M)),
        ('drive home', lambda: go_to(navigator, names.PLACE_HOME)),
    ]
    end_program(run_steps(navigator, steps))


if __name__ == '__main__':
    main()
