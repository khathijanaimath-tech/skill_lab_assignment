from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription([

        Node(
            package='skill_lab_assignment',
            executable='talker',
            name='talker',
            output='screen'
        ),

        Node(
            package='skill_lab_assignment',
            executable='listener',
            name='listener',
            output='screen'
        ),

    ])
