import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseArray, Pose

class DummyGlovePublisher(Node):
    def __init__(self):
        super().__init__('dummy_glove_publisher')

        self.pub = self.create_publisher(PoseArray, '/glove/r_short', 10)

        self.timer = self.create_timer(1, self.publish_data)  # 1 Hz (slow!)

    def publish_data(self):
        msg = PoseArray()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "glove_frame"

        # MUST be at least 10 poses because subscriber indexes 0..9
        for i in range(10):
            pose = Pose()

            # simple structured fake hand motion
            pose.position.x = 0.05 * i
            pose.position.y = 0.02 * i
            pose.position.z = 0.01 * i

            # identity quaternion (no rotation)
            pose.orientation.x = 0.0
            pose.orientation.y = 0.0
            pose.orientation.z = 0.0
            pose.orientation.w = 1.0

            msg.poses.append(pose)

        self.pub.publish(msg)
        self.get_logger().info("Publishing dummy PoseArray")


def main(args=None):
    rclpy.init(args=args)
    node = DummyGlovePublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
