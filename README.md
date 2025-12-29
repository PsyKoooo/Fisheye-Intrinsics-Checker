# Fisheye-Intrinsics-Checker
A ROS node to verify fisheye camera intrinsic calibration


# Build
```bash
cd ~/catkin_ws/src
git clone https://github.com/PsyKoooo/Fisheye-Intrinsics-Checker.git
cd ../
catkin_make
source devel/setup.bash
```
# Modify configuration
```bash
gedit ~/catkin_ws/src/fisheye_undistorter/config/undistort.yaml
```
Replace the intrinsic parameters and image topic in the configuration file with your own.
# Run
Run the following command while playing your bag file.
```bash
roslaunch fisheye_undistorter undistort.launch
```
