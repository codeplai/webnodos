import os
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler
from functools import partial

import rclpy
from rclpy.node import Node
from ament_index_python.packages import get_package_share_directory


class GasWebServer(Node):
    def __init__(self):
        super().__init__('gas_web_server')
        self.declare_parameter('port', 8080)
        port = self.get_parameter('port').value

        web_dir = os.path.join(get_package_share_directory('puente'), 'web')
        handler = partial(SimpleHTTPRequestHandler, directory=web_dir)
        self.server = HTTPServer(('0.0.0.0', port), handler)

        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.get_logger().info(f'Gas dashboard running at http://0.0.0.0:{port}')


def main(args=None):
    rclpy.init(args=args)
    node = GasWebServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.server.shutdown()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
