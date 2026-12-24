# SPDX-FileCopyrightText: 2026 Utaka Mantani
# SPDX-License-Identifier: BSD-3-Clause

import random
import rclpy
from rclpy.node import Node
from rclpy.executors import ExternalShutdownException
from std_msgs.msg import String


BONES = {
    "頭蓋骨": "skull",
    "後頭骨": "occipital bone",
    "前頭骨": "frontal bone",
    "側頭骨": "temporal bone",
    "頭頂骨": "parietal bone",
    "蝶形骨": "sphenoid bone",
    "篩骨": "ethmoid bone",
    "耳小骨": "ossicles",
    "槌骨": "malleus",
    "砧骨": "incus",
    "鐙骨": "stapes",
    "顔面骨": "facial bone",
    "下鼻甲介": "inferior nasal concha",
    "涙骨": "lacrimal bone",
    "鼻骨": "nasal bone",
    "鋤骨": "vomer bone",
    "上顎骨": "maxilla",
    "口蓋骨": "palatine bone",
    "頬骨": "zygomatic bone",
    "下顎骨": "mandible bone",
    "舌骨": "hyoid bone",
    "蝶頭頂縫合": "sphenoparietal suture",
    "矢状縫合": "sagittal suture",
    "冠状縫合": "coronal suture",
    "椎骨": "vertabra",
    "頸椎": "cervical vertebrae",
    "環椎": "atlas",
    "軸椎": "axis",
    "胸椎": "thoracic vertebrae",
    "腰椎": "lumbar vertebrae",
    "仙椎": "sacrum",
    "尾椎": "coccyx",
    "胸骨": "sternum",
    "肋骨": "rib",
    "上肢の骨": "upper limb",
    "肩甲骨": "shoulder blade",
    "鎖骨": "clavicle",
    "上腕骨": "humerus",
    "前腕骨": "forearm bone",
    "橈骨": "radius",
    "尺骨": "ulna",
    "近位手根骨": "proximal carpal bone",
    "遠位手根骨": "distal carpal bone",
    "手根骨": "carpal bone",
    "舟状骨": "scaphoid bone",
    "月状骨": "lunate bone",
    "三角骨": "triquetral bone",
    "豆状骨": "pisiform bone",
    "大菱形骨": "greater rhomboid bone",
    "小菱形骨": "small rhomboid bone",
    "有頭骨": "skull with head",
    "有鈎骨": "hamate bone",
    "中手骨": "metacarpal",
    "手骨": "carpal",
    "指骨": "phalanx bones",
    "基節骨": "proximal phalanges",
    "中節骨": "intermediate phalanges",
    "末節骨": "distal phalanges",
    "下肢の骨": "lower limb",
    "骨盤": "pelvis",
    "坐骨": "ischium",
    "腸骨": "ilium",
    "恥骨": "pubis",
    "大腿骨":"femur",
    "膝蓋骨": "patella",
    "下腿骨": "shinbone",
    "脛骨": "tibia",
    "腓骨": "fibula",
    "近位足根骨": "proximal tarsal bones",
    "遠位足根骨": "distal tarsal bones",
    "足根骨": "tarsal bones",
    "距骨": "talus bone",
    "踵骨": "calcaneus bone",
    "内側楔状骨": "cuneifome mediale bone",
    "中間楔状骨": "coneiforme intermedium bone",
    "外側楔状骨": "cuneiforme laterale bone",
    "立方骨": "cuboideum bone",
    "中足骨": "metatarsal bone",
}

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
        ja_name, en_name = random.choice(list(BONES.items()))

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
