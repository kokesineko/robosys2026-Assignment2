#!/bin/bash
# SPDX-FileCopyrightText: 2026 Utaka Mantani
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"

cd $dir/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build
source install/setup.bash

res=0


ros2 run bone_quiz quiz_publisher --ros-args -p interval:=0.5 &
PUB_PID=$!
sleep 2
timeout 5 ros2 topic echo /bone_quiz std_msgs/msg/String > /tmp/bone_quiz_default.log
pkill -P $PUB_PID 2>/dev/null
kill $PUB_PID 2>/dev/null
wait $PUB_PID 2>/dev/null

cat /tmp/bone_quiz_default.log
grep -q 'の英語名は？' /tmp/bone_quiz_default.log || res=1


ros2 run bone_quiz quiz_publisher --ros-args -p interval:=0.5 -p mode:=en_to_ja &
PUB_PID=$!
sleep 2
timeout 5 ros2 topic echo /bone_quiz std_msgs/msg/String > /tmp/bone_quiz_en.log
pkill -P $PUB_PID 2>/dev/null
kill $PUB_PID 2>/dev/null
wait $PUB_PID 2>/dev/null

cat /tmp/bone_quiz_en.log
grep -q 'in Japanese?' /tmp/bone_quiz_en.log || res=1


ros2 run bone_quiz quiz_publisher --ros-args -p interval:=-1.0 &
PUB_PID=$!
sleep 2
timeout 10 ros2 topic echo /bone_quiz std_msgs/msg/String > /tmp/bone_quiz_fallback.log
pkill -P $PUB_PID 2>/dev/null
kill $PUB_PID 2>/dev/null
wait $PUB_PID 2>/dev/null
pkill -f quiz_publisher 2>/dev/null

cat /tmp/bone_quiz_fallback.log
grep -q 'data:' /tmp/bone_quiz_fallback.log || res=1

exit $res
