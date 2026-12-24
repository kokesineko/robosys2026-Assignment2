# SPDX-FileCopyrightText: 2026 Utaka Mantani
# SPDX-License-Identifier: BSD-3-Clause

import random
import rclpy
from rclpy.node import Node
from rclpy.executors import ExternalShutdownException
from std_msgs.msg import String


BONES = [
    ('頭蓋骨', 'skull'),
    ('鎖骨', 'clavicle'),
    ('肩甲骨', 'scapula'),
    ('胸骨', 'sternum'),
    ('肋骨', 'rib'),
    ('脊椎', 'spine'),
    ('上腕骨', 'humerus'),
    ('橈骨', 'radius'),
    ('尺骨', 'ulna'),
    ('骨盤', 'pelvis'),
    ('大腿骨', 'femur'),
    ('膝蓋骨', 'patella'),
    ('脛骨', 'tibia'),
    ('腓骨', 'fibula'),
]


class QuizPublisher(Node):

    def __init__(self):
        super().__init__('quiz_publisher')
        self.pub = self.create_publisher(String, 'bone_quiz', 10)

        self.declare_parameter('interval', 2.0)
        self.declare_parameter('mode', 'ja_to_en')

        interval = float(self.get_parameter('interval').value)
        if interval <= 0.0:
            self.get_logger().warning(
                'interval must be > 0.0; using default 2.0s'
            )
            interval = 2.0

        self.index = 0
        self.create_timer(interval, self.cb)

    def cb(self):
        mode = str(self.get_parameter('mode').value)
        ja_name, en_name = random.choice(BONES)

        msg = String()
        if mode == 'en_to_ja':
            msg.data = f'Q{self.index + 1}: What is "{en_name}" in Japanese?'
        elif mode == 'with_answer':
            msg.data = f'Q{self.index + 1}: {ja_name} -> {en_name}'
        else:
            msg.data = f'Q{self.index + 1}: 「{ja_name}」の英語名は？'

        self.pub.publish(msg)
        self.index += 1


def main():
    rclpy.init()
    node = QuizPublisher()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
