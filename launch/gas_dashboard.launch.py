from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        # rosbridge websocket server on port 9090
        Node(
            package='rosbridge_server',
            executable='rosbridge_websocket',
            name='rosbridge_websocket',
            parameters=[{'port': 9090}],
        ),
        # HTTP server for the dashboard
        Node(
            package='puente',
            executable='gas_web_server',
            name='gas_web_server',
            parameters=[{'port': 8080}],
        ),
    ])
