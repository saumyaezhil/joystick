import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist

class JoyToTwist(Node):
    def __init__(self):
        super().__init__('joy_to_twist')
        self.subscription = self.create_subscription(Joy, 'joy', self.joy_callback, 10)
        self.publisher = self.create_publisher(Twist, 'cmd_vel', 10)
        self.last_axes = []
        self.get_logger().info("Joystick to Twist node started")

    def normalize(self, value):
        # Raw values are ~0 to 255, center ~127
        return (value - 127.0) / 127.0

    def joy_callback(self, msg: Joy):
        twist = Twist()

        if len(msg.axes) >= 2:
            forward = self.normalize(msg.axes[1])  # Forward/backward
            turn = self.normalize(msg.axes[0])     # Left/right

            twist.linear.x = forward
            twist.angular.z = turn

            self.publisher.publish(twist)

            # Only print if joystick values changed significantly
            if self.last_axes != msg.axes:
                move_desc = []
                if abs(forward) > 0.1:
                    move_desc.append(f"Forward/Backward: {forward:.2f}")
                if abs(turn) > 0.1:
                    move_desc.append(f"Turn: {turn:.2f}")
                if move_desc:
                    self.get_logger().info(" | ".join(move_desc))

        self.last_axes = list(msg.axes)

def main(args=None):
    rclpy.init(args=args)
    node = JoyToTwist()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
