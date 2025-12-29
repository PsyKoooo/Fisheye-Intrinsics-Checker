#!/usr/bin/python3
import rospy
from sensor_msgs.msg import CompressedImage
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np

class FisheyeUndistorter:
    def __init__(self):
        rospy.init_node('fisheye_undistorter', anonymous=True)
        K_list = rospy.get_param('~K',[[466.4489569242989, 0.0,                664.5593868860692],
                                      [0.0,               466.55486175749604, 464.9811797562951],
                                      [0.0,               0.0,                1.0]])
        D_list = rospy.get_param('~D',[-0.016713823466436, -0.002508662912947, 0.001825356023822, -0.000588902061021])
        topic = rospy.get_param('~image_topic', "/left_camera/image")
        self.bridge = CvBridge()
        self.K = np.array(K_list)                 
        self.D = np.array(D_list)
        self.Knew = self.K.copy()
        self.Knew[(0,1), (0,1)] = 0.8 * self.Knew[(0,1), (0,1)]
        if(topic.endswith("/image")):
            self.sub = rospy.Subscriber(topic, Image, self.image_callback)
        else:
            self.sub = rospy.Subscriber(topic, CompressedImage, self.image_compressed_callback)
        self.pub = rospy.Publisher('/camera/image_undistorted', Image, queue_size=1)
    def image_callback(self, msg):
        cv_img = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        self.process_and_publish(cv_img)
    def image_compressed_callback(self, msg):
        np_arr = np.frombuffer(msg.data, np.uint8)
        cv_img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        self.process_and_publish(cv_img)
    def process_and_publish(self, cv_img):
        undistorted = cv2.fisheye.undistortImage(cv_img, self.K, D=self.D, Knew=self.Knew)
        out_msg = self.bridge.cv2_to_imgmsg(undistorted, encoding='bgr8')
        out_msg.header.stamp = rospy.Time.now()
        out_msg.header.frame_id = "camera"
        self.pub.publish(out_msg)

if __name__ == '__main__':
    try:
        node = FisheyeUndistorter()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass

