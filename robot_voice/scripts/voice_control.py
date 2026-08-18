#!/usr/bin/env python
# -*- coding: UTF-8 -*-

import rospy
from std_msgs.msg import String
from geometry_msgs.msg import Twist

class VoiceToWprNode:
    def __init__(self):
        # Initialize the ROS node
        rospy.init_node('voice_to_wpr', anonymous=True)
       
        # Initialize variables
        self.speed = 0.5  # Set a default speed for the movement commands
        self.msg = Twist()  # Create a Twist message instance for movement commands
       
        # Create a publisher for the 'wpr_ask' topic and for robot movement commands
        self.publisher = rospy.Publisher('wpr_ask', String, queue_size=10)
        self.pub_ = rospy.Publisher('cmd_vel', Twist, queue_size=1)
       
        # Subscribe to the 'voiceWords' topic
        rospy.Subscriber('voiceWords', String, self.callback)

    def callback(self, msg):
        # Log the received message (optional)
        rospy.loginfo("Received from voiceWords: %s", msg.data)
       
        # Car control commands
        if "前进" in msg.data:
            self.msg.linear.x = self.speed
            self.msg.angular.z = 0
        elif "左转弯" in msg.data or "左转" in msg.data:
            if self.msg.linear.x != 0:
                if self.msg.angular.z < self.speed:
                    self.msg.angular.z += 0.05
                else:
                    self.msg.angular.z = self.speed * 2
            else:
                self.msg.angular.z = self.speed * 2
        elif "右转弯" in msg.data or "右转" in msg.data:
            if self.msg.linear.x != 0:
                if self.msg.angular.z > -self.speed:
                    self.msg.angular.z -= 0.05
                else:
                    self.msg.angular.z = -self.speed * 2
            else:
                self.msg.angular.z = -self.speed * 2
        elif "后退" in msg.data:
            self.msg.linear.x = -self.speed
            self.msg.angular.z = 0
        elif "停止" in msg.data or "停" in msg.data:
            self.msg = Twist()
       
        # Publish the message to control the robot
        self.pub_.publish(self.msg)
       
        # For non-movement commands, publish to 'wpr_ask' topic
        if "前进" not in msg.data and "左转弯" not in msg.data and "右转弯" not in msg.data and "后退" not in msg.data and ("停止" not in msg.data or "停" not in msg.data) and "左转" not  in msg.data and "右转" not in msg.data:
            self.publisher.publish(msg)

    def run(self):
        # Keep the script running until the node is stopped
        rospy.spin()

if __name__ == '__main__':
    try:
        voice_to_wpr_node = VoiceToWprNode()
        voice_to_wpr_node.run()
    except rospy.ROSInterruptException:
        pass
