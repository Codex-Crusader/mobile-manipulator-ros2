"""Call a ROS service and repeat the call until there is an answer."""

import rclpy

ANSWER_TIMEOUT_S = 2.0


def call_service(node, service_type, name, request):
    """Return the answer of a service, or None when ROS stops.

    The first answer can get lost while ROS discovery is not complete. Without a time limit,
    the program then waits forever.
    """
    client = node.create_client(service_type, name)
    while rclpy.ok():
        if not client.wait_for_service(timeout_sec=ANSWER_TIMEOUT_S):
            node.get_logger().info(f'Waiting for {name}')
            continue
        future = client.call_async(request)
        rclpy.spin_until_future_complete(node, future, timeout_sec=ANSWER_TIMEOUT_S)
        if future.done() and future.result() is not None:
            return future.result()
    return None
