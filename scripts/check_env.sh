#!/usr/bin/env bash
set -e

echo "=== ROS 2 & Gazebo Environment Check ==="
echo "ROS_DISTRO:   ${ROS_DISTRO:-NOT SET}"
echo "The next four variables are for WSL2 only. On Linux, NOT SET is correct."
echo "GZ_IP:        ${GZ_IP:-NOT SET}"
echo "GZ_PARTITION: ${GZ_PARTITION:-NOT SET}"
echo "LIBGL_ALWAYS_SOFTWARE: ${LIBGL_ALWAYS_SOFTWARE:-NOT SET}"
echo "QT_QPA_PLATFORM:       ${QT_QPA_PLATFORM:-NOT SET}"

command -v xacro >/dev/null && echo "xacro: OK" || echo "xacro: MISSING"
command -v gz >/dev/null && echo "gz: OK ($(gz sim --version 2>/dev/null | head -n 1))" || echo "gz: MISSING"
echo "Done."
