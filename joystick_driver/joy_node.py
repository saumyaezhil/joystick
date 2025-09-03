import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
import evdev

class JoyNode(Node):
    def __init__(self):
        super().__init__('joy_node')
        self.publisher_ = self.create_publisher(Joy, 'joy', 10)

        # auto-detect joystick device
        devices = [evdev.InputDevice(fn) for fn in evdev.list_devices()]
        self.device = None
        for dev in devices:
            if 'Joystick' in dev.name or 'Gamepad' in dev.name:
                self.device = dev
                break

        if not self.device:
            raise RuntimeError("No joystick device found!")

        self.get_logger().info(f"Using joystick: {self.device.fn} - {self.device.name}")

        self.timer = self.create_timer(0.05, self.publish_joy)

    def publish_joy(self):
        msg = Joy()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.axes = []
        msg.buttons = []

        try:
            for event in self.device.read():
                if event.type == evdev.ecodes.EV_ABS:
                    msg.axes.append(event.value)
                elif event.type == evdev.ecodes.EV_KEY:
                    msg.buttons.append(event.value)

            if msg.axes or msg.buttons:
                self.publisher_.publish(msg)

        except BlockingIOError:
            pass  # no new events
        except OSError as e:
            self.get_logger().error(f"Joystick disconnected: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = JoyNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
