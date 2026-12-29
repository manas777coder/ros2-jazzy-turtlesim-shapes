# ROS 2 Jazzy Turtlesim Shapes

ROS 2 Jazzy Python package (`turtle_py`) containing `cube.py` to drive the `turtlesim` turtle along a cube trajectory.

## Build & Run

source /opt/ros/jazzy/setup.bash
cd ~/turtle_ws
colcon build --packages-select turtle_py
source install/setup.bash
ros2 run turtlesim turtlesim_node
ros2 run turtle_py cube
