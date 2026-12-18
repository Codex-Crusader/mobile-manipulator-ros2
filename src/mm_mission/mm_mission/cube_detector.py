"""Find the red cube in the camera image and publish where it is."""

import math

import cv2
from cv_bridge import CvBridge
from geometry_msgs.msg import Point
from mm_mission import names
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import Image

# Red is at both ends of the hue range (0 to 180 in OpenCV). Each tuple is (hue, saturation, value).
RED_LOW_HSV = ((0, 120, 50), (10, 255, 255))
RED_HIGH_HSV = ((170, 120, 50), (180, 255, 255))
MIN_AREA_PX = 200


class CubeDetector(Node):
    """Publishes the cube position on /cube/detection, and nothing when there is no cube."""

    def __init__(self):
        super().__init__('cube_detector')
        self.bridge = CvBridge()
        self.depth = None
        self.publisher = self.create_publisher(Point, names.CUBE_DETECTION_TOPIC, 10)
        self.create_subscription(Image, names.CAMERA_DEPTH_TOPIC, self.on_depth, 10)
        self.create_subscription(Image, names.CAMERA_IMAGE_TOPIC, self.on_image, 10)

    def on_depth(self, msg):
        """Keep the newest depth image."""
        self.depth = self.bridge.imgmsg_to_cv2(msg, '32FC1')

    def on_image(self, msg):
        """Find the biggest red area and publish its center and distance."""
        if self.depth is None:
            return
        hsv = cv2.cvtColor(self.bridge.imgmsg_to_cv2(msg, 'bgr8'), cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, *RED_LOW_HSV) | cv2.inRange(hsv, *RED_HIGH_HSV)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            return
        biggest = max(contours, key=cv2.contourArea)
        if cv2.contourArea(biggest) < MIN_AREA_PX:
            return

        left, top, width, height = cv2.boundingRect(biggest)
        column = left + width // 2
        row = top + height // 2
        distance = float(self.depth[row, column])
        if not math.isfinite(distance):
            return
        self.publisher.publish(Point(x=float(column - msg.width // 2), y=0.0, z=distance))


def main(args=None):
    """Run the detector until Ctrl+C."""
    rclpy.init(args=args)
    node = CubeDetector()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
