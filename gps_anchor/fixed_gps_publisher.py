#!/usr/bin/env python3

import math

from geographic_msgs.msg import GeoPointStamped
from sensor_msgs.msg import NavSatFix
import rclpy
from rclpy.node import Node


class FixedGPSPublisher(Node):
    def __init__(self):
        super().__init__('fixed_gps_publisher')

        # Subscribe to gp_origin
        self.subscription = self.create_subscription(
            GeoPointStamped,
            '/tarot650/global_position/gp_origin',
            self.gp_origin_callback,
            10
        )

        self.publisher_ = self.create_publisher(NavSatFix, 'gps/fix', 10)

        # Optional start position, used until a gp_origin message arrives
        self.declare_parameter('latitude', math.nan)
        self.declare_parameter('longitude', math.nan)
        self.declare_parameter('altitude', 0.0)
        self.lat = self.get_parameter('latitude').value
        self.lon = self.get_parameter('longitude').value
        self.alt = self.get_parameter('altitude').value
        self.timer = self.create_timer(1.0, self.publish_fix)

    def gp_origin_callback(self, msg: GeoPointStamped):
        self.lat = msg.position.latitude
        self.lon = msg.position.longitude
        self.alt = msg.position.altitude

    def publish_fix(self):
        # Without a position yet, a fix would place the map at 0 N, 0 E
        if math.isnan(self.lat) or math.isnan(self.lon):
            return
        msg = NavSatFix()
        msg.latitude = self.lat
        msg.longitude = self.lon
        msg.altitude = self.alt
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'map'
        self.publisher_.publish(msg)

def main():
    rclpy.init()
    node = FixedGPSPublisher()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
