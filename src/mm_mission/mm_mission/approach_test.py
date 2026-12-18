"""Run approach_cube() once. Start the simulation and cube_detector first."""

from mm_mission.approach import approach_cube
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter


def main(args=None):
    """Approach the cube and print the result."""
    rclpy.init(args=args)
    node = Node('approach_test', parameter_overrides=[Parameter('use_sim_time', value=True)])
    result = approach_cube(node)
    node.get_logger().info(f'approach_cube returned {result}')
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
