#!/usr/bin/env python3

import rospy 

from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
import numpy as np

class TalkerClass:
    def __init__(self):
        rospy.init_node("navigation_node", anonymous=True)
        self.publisher = rospy.Publisher("/cmd_vel", Twist, queue_size=10)
        self.subscriber = rospy.Subscriber ("/base_scan", LaserScan, self.callback)
        self.rate = rospy.Rate(10)
        rospy.spin()
    
    def callback(self, scan_data):
        ranges = np.array(scan_data.ranges)
        ranges = ranges[( ~np.isnan(ranges)) & (ranges > 0.0)]

        msg = Twist()
        threshold = 1.0
        front_angle = 30
        total_samples = len(scan_data.ranges)
        mid_index = total_samples // 2
        sector_width = int((front_angle / 220.0) * total_samples)
        front_ranges = scan_data.ranges[mid_index - sector_width: mid_index + sector_width]
        left_ranges = scan_data.ranges [:mid_index - sector_width]
        right_ranges = scan_data.ranges [mid_index + sector_width:]
        valid_front_ranges = [r for r in front_ranges if not np.isnan(r) and r > 0.0]
        valid_left_ranges = [r for r in left_ranges if not np.isnan(r) and r > 0.0]
        valid_right_ranges = [r for r in right_ranges if not np.isnan(r) and r > 0.0]

        if valid_front_ranges and min(valid_front_ranges) > threshold:
            msg.linear.x = 0.9
            msg.angular.z = 0.0
        elif (
            (not valid_left_ranges or min(valid_left_ranges) < threshold) and
            (not valid_right_ranges or min(valid_right_ranges) < threshold)
         and (valid_front_ranges and min(valid_front_ranges) < threshold)
        ):
            msg.linear.x =  0.0
            msg.angular.z = -1.2
        elif valid_left_ranges and min(valid_left_ranges) < min(valid_right_ranges):
            msg.linear.x = 0.2
            msg.angular.z = 0.6
        elif valid_right_ranges and min(valid_right_ranges) < min(valid_left_ranges):
            msg.linear.x = 0.2
            msg.angular.z = -0.6
        else:
            msg.linear.x = 0.0
            msg.angular.z = 0.0

        
        self.publisher.publish(msg)

if __name__ == '__main__':
    try:
        talker = TalkerClass()
    except rospy.ROSInterruptException:
        pass