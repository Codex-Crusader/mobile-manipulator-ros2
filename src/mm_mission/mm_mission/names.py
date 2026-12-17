"""The names we all use, from docs/PLAN.md section 4 and docs/NAMING.md.

Import names from here instead of typing the strings yourself:

    from mm_mission import names
    self.create_subscription(Point, names.CUBE_DETECTION_TOPIC, self.on_cube, 10)

Then your code works with the other parts even if they are not written yet.
To change or add a name, change the docs and this file in the same pull request.
"""

# Frames
BASE_FOOTPRINT_FRAME = 'base_footprint'
BASE_FRAME = 'base_link'
LIDAR_FRAME = 'lidar_link'
CAMERA_FRAME = 'camera_link'
IMU_FRAME = 'imu_link'
GRIPPER_FRAME = 'gripper_link'
ODOM_FRAME = 'odom'
MAP_FRAME = 'map'

# Joints
WHEEL_JOINTS = [
    'front_left_wheel_joint',
    'front_right_wheel_joint',
    'rear_left_wheel_joint',
    'rear_right_wheel_joint',
]
ARM_JOINTS = ['turret_joint', 'shoulder_joint', 'elbow_joint', 'wrist_joint']
FINGER_JOINTS = ['left_finger_joint', 'right_finger_joint']

# Controllers and MoveIt
JOINT_STATE_BROADCASTER = 'joint_state_broadcaster'
ARM_CONTROLLER = 'arm_controller'
GRIPPER_CONTROLLER = 'gripper_controller'
ARM_GROUP = 'arm'
GRIPPER_GROUP = 'gripper'

# Named poses
ARM_HOME = 'home'
ARM_READY = 'ready'
ARM_GRASP = 'grasp'
ARM_CARRY = 'carry'
ARM_PLACE = 'place'
GRIPPER_OPEN = 'open'
GRIPPER_CLOSED = 'closed'

# Topics
CMD_VEL_TOPIC = '/cmd_vel'
ODOM_TOPIC = '/odom'
SCAN_TOPIC = '/scan'
IMU_TOPIC = '/imu'
CAMERA_IMAGE_TOPIC = '/camera/image'
CAMERA_DEPTH_TOPIC = '/camera/depth_image'
CAMERA_INFO_TOPIC = '/camera/camera_info'
JOINT_STATES_TOPIC = '/joint_states'
CLOCK_TOPIC = '/clock'
# geometry_msgs/msg/Point: x = pixels from the image center (negative is left),
# z = distance to the cube in meters, y = 0.
CUBE_DETECTION_TOPIC = '/cube/detection'

# Places on the map, saved in mm_navigation/config/places.yaml
PLACE_HOME = 'home'
PLACE_PICKUP = 'pickup'
PLACE_DROPOFF = 'dropoff'

# Gazebo models
ROBOT_MODEL = 'mm_robot'
CUBE_MODEL = 'red_cube'
TABLE_MODEL = 'table'
DROPOFF_MODEL = 'dropoff_zone'
WORLD_NAME = 'room'
