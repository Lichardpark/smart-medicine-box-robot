# 智能药箱机器人 —— 语音交互系统（ROS）

> 本科毕业设计 · 基于 ROS 的智能药箱机器人语音交互模块

## 项目简介

基于 ROS 设计智能药箱机器人语音交互系统：支持语音唤醒、离线语音识别（科大讯飞）、
语音合成（TTS），接入文心一言大模型完成语义理解与陪聊，实现
`语音指令 → 语义理解 → 动作执行` 的完整链路；搭载激光雷达实现自动避障与语音控制移动。

## 系统架构

```
语音指令 ──▶ 讯飞语音识别(ASR) ──▶ 文心一言语义理解 ──▶ 动作/指令下发 ──▶ 底盘运动控制
     ▲                                                              │
     └────────────── 语音合成(TTS) 播报回复 ◀───────────────────────┘
```

## 功能包

| 功能包 | 功能 |
|--------|------|
| `mbot_description` | 机器人 URDF 模型（含相机、激光雷达） |
| `mbot_gazebo` | Gazebo 仿真环境 |
| `robot_voice` | 科大讯飞语音识别/合成（ASR/TTS），语音指令转速度控制 |
| `wenxin_chat` | 文心一言大模型语义理解与陪聊 |

## 快速开始

```bash
# 启动 Gazebo 仿真环境
roslaunch mbot_gazebo robot_gazebo.launch

# 启动语音控制
roslaunch robot_voice robot_control_voice.launch

# 启动文心一言聊天节点
rosrun wenxin_chat chat.py
```

## 密钥配置（重要）

真实密钥**不要提交到仓库**，请按以下方式配置：

- **文心一言**：设置环境变量
  ```bash
  export WENXIN_API_KEY="你的 API Key"
  export WENXIN_SECRET_KEY="你的 Secret Key"
  ```
- **科大讯飞**：在 `robot_voice/src/iat_publish.cpp`、`tts_subscribe.cpp` 中
  将 `appid = YOUR_XUNFEI_APPID` 替换为你自己的讯飞 AppID。

## 开发环境

- **ROS**：Noetic（Ubuntu 20.04）
- **语言**：C++、Python3
- **依赖**：科大讯飞 MSC SDK（`robot_voice/libs/`，需自行下载）、文心一言 API、激光雷达
