#!/usr/bin/env python3
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    # The RViz config expects the topics in this namespace
    namespace = 'robot_namespace'

    rviz_config = os.path.join(
        get_package_share_directory('gps_anchor'),
        'rviz',
        'rviz_satellite_config.rviz'
    )

    # Declare launch arguments for runtime configuration
    lat_arg = DeclareLaunchArgument('latitude', default_value='49.4401')
    lon_arg = DeclareLaunchArgument('longitude', default_value='7.7491')
    alt_arg = DeclareLaunchArgument('altitude', default_value='0.0')

    # GPS publisher node
    gps_node = Node(
        package='gps_anchor',
        executable='fixed_gps_publisher',
        name='fixed_gps_publisher',
        namespace=namespace,
        output='screen',
        parameters=[{
            'latitude': LaunchConfiguration('latitude'),
            'longitude': LaunchConfiguration('longitude'),
            'altitude': LaunchConfiguration('altitude')
        }]
    )

    # RViz node
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        namespace=namespace,
        output='screen',
        arguments=['-d', rviz_config]
    )

    # Polygon node
    polygon_node = Node(
        package='gps_anchor',
        executable='gps_polygon_collector',
        name='gps_polygon_collector',
        namespace=namespace,
        output='screen'
    )

    return LaunchDescription([
        lat_arg,
        lon_arg,
        alt_arg,
        gps_node,
        rviz_node,
        polygon_node
    ])
