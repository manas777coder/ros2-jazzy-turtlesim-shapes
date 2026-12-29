#!/usr/bin/env python3

import math

from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose


class CubeNode(Node):
    def __init__(self):
        super().__init__('cube_node')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 1)
        self.subscription = self.create_subscription(
            Pose, '/turtle1/pose', self.pose_callback, 10)
        self.timer = self.create_timer(0.02, self.draw_cube)

        self.edge_length = 3.0
        self.distance_tolerance = 0.001
        self.angle_tolerance = 0.001
        self.linear_speed = 0.5
        self.angular_speed = 0.6
        self.state = 'move'
        self.point_index = 0
        self.pose = None

        self.points = [
            (5.0, 5.0), (8.0, 5.0), (8.0, 8.0), (5.0, 8.0),
            (5.0, 5.0),
            (7.1213203436, 7.1213203436),
            (10.1213203436, 7.1213203436),
            (10.1213203436, 10.1213203436),
            (7.1213203436, 10.1213203436),
            (7.1213203436, 7.1213203436),
            (5.0, 5.0),
            (8.0, 5.0),
            (10.1213203436, 7.1213203436),
            (10.1213203436, 10.1213203436),
            (8.0, 8.0),
            (5.0, 8.0),
            (7.1213203436, 10.1213203436),
        ]

    def normalize_angle(self, angle):
        while angle > math.pi:
            angle -= 2.0 * math.pi
        while angle < -math.pi:
            angle += 2.0 * math.pi
        return angle

    def pose_callback(self, pose):
        self.pose = pose

    def publish_velocity(self, linear=0.0, angular=0.0):
        command = Twist()
        command.linear.x = linear
        command.angular.z = angular
        self.publisher.publish(command)

    def draw_cube(self):
        if self.pose is None:
            return

        if self.point_index >= len(self.points):
            self.publish_velocity()
            self.timer.cancel()
            self.get_logger().info(
                '3D-looking cube with 3-unit edges drawn.')
            return

        target_x, target_y = self.points[self.point_index]
        dx = target_x - self.pose.x
        dy = target_y - self.pose.y
        distance = math.sqrt(dx * dx + dy * dy)

        if distance <= self.distance_tolerance:
            self.publish_velocity()
            self.point_index += 1
            self.state = 'move'
            return

        target_yaw = math.atan2(dy, dx)
        angle_error = self.normalize_angle(target_yaw - self.pose.theta)

        if abs(angle_error) > self.angle_tolerance:
            angular = max(
                -self.angular_speed,
                min(self.angular_speed, 1.5 * angle_error))
            self.publish_velocity(angular=angular)
        else:
            linear = min(
                self.linear_speed,
                max(0.05, 1.5 * distance))
            self.publish_velocity(linear=linear)


def main(args=None):
    rclpy.init(args=args)
    node = CubeNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
