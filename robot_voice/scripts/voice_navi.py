#!/usr/bin/env python
# -*- coding: UTF-8 -*-

import rospy
from geometry_msgs.msg import Pose, Point, Quaternion
from std_msgs.msg import String
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal
import actionlib
from std_msgs.msg import String

class voice_navi:
    def __init__(self):
        rospy.init_node('voice_navi')
        rospy.on_shutdown(self.cleanup)

        # Define target point
        self.goals = [
            Pose(Point(4.94, 3.73, 0.0), Quaternion(0.0, 0.0, 1, 0)),
            Pose(Point(-1.67, 3.89, 0.0), Quaternion(0.0, 0.0, -0.826, 0.562)),
            Pose(Point(-7.178, -3.39, 0.0), Quaternion(0.0, 0.0, -0.778692202686, 0.627406131207)),
            Pose(Point(-2.75, -5.34, 0.0), Quaternion(0.0, 0.0, -0.527, 0.849)),
            Pose(Point(5.28629159927, -5.16354560852, 0.0), Quaternion(0.0, 0.0, -0.236227599934, 0.971697751891)),
            Pose(Point(-6.98789024353, 1.28475999832, 0.0), Quaternion(0.0, 0.0, 1, 0)),
        ]
        # Initialize SimpleActionClient, specify move_base as action server
        self.client = actionlib.SimpleActionClient('move_base', MoveBaseAction) 
        self.client.wait_for_server()

        self.tts_publisher = rospy.Publisher('voice_Words', String , queue_size=1)
        self.tts_msg = String()

        # Subscribe to voice output
        rospy.Subscriber('voiceWords', String, self.speechCb)

    def speechCb(self, msg):
        rospy.loginfo(msg.data)

        if msg.data.find("餐厅") > -1:

            self.tts_msg.data = "好的，我带您去"
            self.tts_publisher.publish(self.tts_msg)

            self.send_goal(self.goals[0])
            self.tts_msg.data = "到达餐厅"
            self.tts_publisher.publish(self.tts_msg)

        elif msg.data.find("客厅") > -1:

            self.tts_msg.data = "好的，我带您去"
            self.tts_publisher.publish(self.tts_msg)

            self.send_goal(self.goals[1])
            self.tts_msg.data = "到达客厅"
            self.tts_publisher.publish(self.tts_msg)

        elif msg.data.find("次卧") > -1:

            self.tts_msg.data = "好的，我带您去"
            self.tts_publisher.publish(self.tts_msg)

            self.send_goal(self.goals[2])
            self.tts_msg.data = "到达次卧"
            self.tts_publisher.publish(self.tts_msg)

        elif msg.data.find("储物间") > -1:

            self.tts_msg.data = "好的，我带您去"
            self.tts_publisher.publish(self.tts_msg)
            
            self.send_goal(self.goals[3])
            self.tts_msg.data = "到达储物间"
            self.tts_publisher.publish(self.tts_msg)

        elif msg.data.find("主卧") > -1:

            self.tts_msg.data = "好的，我带您去"
            self.tts_publisher.publish(self.tts_msg)
            
            self.send_goal(self.goals[4])
            self.tts_msg.data = "到达主卧"
            self.tts_publisher.publish(self.tts_msg)

        elif msg.data.find("书房") > -1:

            self.tts_msg.data = "好的，我带您去"
            self.tts_publisher.publish(self.tts_msg)
            
            self.send_goal(self.goals[5])
            self.tts_msg.data = "到达书房"
            self.tts_publisher.publish(self.tts_msg)
    
        elif msg.data.find("你好") > -1:

            self.tts_msg.data = "我在，有什么可以帮您"
            self.tts_publisher.publish(self.tts_msg)

    def send_goal(self, goal):
        # Define the target type as MoveBaseGoal
        move_goal = MoveBaseGoal()
        move_goal.target_pose.header.frame_id = "map"
        move_goal.target_pose.pose = goal
        self.client.send_goal(move_goal)
        self.client.wait_for_result()

    def cleanup(self):
        self.client.cancel_all_goals()

if __name__=="__main__":
    
    try:
        voice_navi()
        rospy.spin()
    except:
        pass
