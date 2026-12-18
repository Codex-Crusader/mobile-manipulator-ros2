"""Drive home, pickup, drop-off, and home again. Test for go_to()."""

from mm_mission import names
from mm_mission.navigation import go_to, make_navigator
import rclpy

ROUTE = [names.PLACE_HOME, names.PLACE_PICKUP, names.PLACE_DROPOFF, names.PLACE_HOME]


def main(args=None):
    """Visit every place once and stop at the first failure."""
    rclpy.init(args=args)
    navigator = make_navigator('go_to_places')

    if all(go_to(navigator, place) for place in ROUTE):
        navigator.get_logger().info('Visited all places')
    rclpy.shutdown()


if __name__ == '__main__':
    main()
