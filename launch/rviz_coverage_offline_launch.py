#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
from nav2_common.launch import ReplaceString
import os


def generate_launch_description():

    namespace = 'robot_namespace'

    share_dir = get_package_share_directory('gps_anchor')

    # Fill the tile folder into the RViz config at launch time
    rviz_config = ReplaceString(
        source_file=os.path.join(share_dir, 'rviz', 'offline_map.rviz'),
        replacements={'<tiles_dir>': LaunchConfiguration('tiles_dir')}
    )

    return LaunchDescription([

        DeclareLaunchArgument(
            'tiles_dir',
            default_value=os.path.join(share_dir, 'offline_tiles'),
            description='Absolute path of a folder with {z}/{x}/{y}.png tiles'
        ),

        # Fake GPS origin
        Node(
            package='gps_anchor',
            executable='fake_gp_origin',
            name='fake_gp_origin',
            namespace=namespace,
            output='screen'
        ),

        # Converts gp_origin → NavSatFix
        Node(
            package='gps_anchor',
            executable='fixed_gps_publisher',
            name='fixed_gps_publisher',
            namespace=namespace,
            output='screen'
        ),

        # RViz
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            namespace=namespace,
            arguments=['-d', rviz_config],
            output='screen'
        ),
    ])
