#!/usr/bin/env python3

import os
import requests
import json
import rospy
from std_msgs.msg import String

class ErnieBotClient:
    def __init__(self):
        # 从环境变量读取密钥，避免在代码中硬编码真实 API Key
        self.api_key = os.environ.get("WENXIN_API_KEY", "")
        self.secret_key = os.environ.get("WENXIN_SECRET_KEY", "")
        self.access_token = self.get_access_token()

    def get_access_token(self):
        url = "https://aip.baidubce.com/oauth/2.0/token"
        params = {"grant_type": "client_credentials", "client_id": self.api_key, "client_secret": self.secret_key}
        response = requests.post(url, params=params).json()
        return response.get("access_token")

    def send_request(self, message):
        url = "https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/completions_pro?access_token=" + self.get_access_token()
        payload = json.dumps({
            "messages": [{"role": "user", "content": message}],
            "system": "你是机器人小白",
            "disable_search": False,
            "enable_citation": False
        })
        headers = {'Content-Type': 'application/json'}
        response = requests.request("POST", url, headers=headers, data=payload).json()
        return response.get("result")  # 返回 result 字段

def callback(data):
    client = ErnieBotClient()
    response = client.send_request(data.data)
    rospy.loginfo("Received response: %s" % response)
    response_publisher.publish(response)

def ernie_bot_listener():
    global response_publisher
    rospy.init_node('ernie_bot_listener', anonymous=True)

    response_publisher = rospy.Publisher('voice_Words', String, queue_size=10)
    rospy.Subscriber("wpr_ask", String, callback)

    rospy.spin()

if __name__ == '__main__':
    try:
        ernie_bot_listener()
    except rospy.ROSInterruptException:
        pass
