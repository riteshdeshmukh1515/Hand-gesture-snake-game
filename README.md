# 🐍 Hand Gesture Snake Game

An interactive AI-powered Snake Game controlled entirely through real-time hand gestures using computer vision and gesture recognition technologies. This project combines OpenCV, MediaPipe, and Pygame to create a fun and innovative gaming experience where players control the snake using their hand movements captured through a webcam.

---

# 📌 Project Overview

Traditional snake games use keyboard controls, but this project introduces a touchless gaming experience using Artificial Intelligence and Computer Vision.

The system detects hand landmarks using MediaPipe and analyzes the relative positions of the thumb and index finger to determine movement directions. The detected gestures are then used to control the snake in real time.

This project demonstrates the practical implementation of:

* Hand Tracking
* Gesture Recognition
* Real-Time Computer Vision
* Human-Computer Interaction
* Game Development using Python

---

# 🚀 Features

## 🎮 Real-Time Gesture Control

* Control snake movement using hand gestures
* No keyboard required for gameplay
* Smooth gesture-based interaction

## 📷 Live Webcam Integration

* Real-time webcam feed
* Hand landmark visualization
* Gesture tracking with OpenCV

## 🐍 Snake Gameplay

* Classic snake mechanics
* Snake grows after eating food
* Collision detection system
* Dynamic score tracking

## 🍎 Food System

* Random food generation
* Grid-based spawning logic
* Collision-based food collection

## 📊 Live Statistics

* Current score display
* Snake length tracking
* Real-time direction monitoring

## 🎨 Enhanced UI

* Modern dark-themed interface
* Styled snake head and body
* Webcam + game screen layout
* Visual fingertip indicators

---

# 🧠 Technologies Used

| Technology | Purpose                               |
| ---------- | ------------------------------------- |
| Python     | Core programming language             |
| OpenCV     | Webcam capture and image processing   |
| MediaPipe  | Hand tracking and gesture recognition |
| Pygame     | Game development and rendering        |
| NumPy      | Numerical operations                  |

---

# ⚙️ System Requirements

* Python 3.10 or above
* Webcam
* Windows/Linux/MacOS

---

# 📂 Project Structure

```text id="6v2j7w"
hand-gesture-snake-game/
│
├── snakehand.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore

```

---

# 📦 Installation

## 1️⃣ Clone the Repository

```bash id="d8a8y7"
git clone https://github.com/yourusername/hand-gesture-snake-game.git
```

---

## 2️⃣ Navigate to Project Directory

```bash id="0nm7i8"
cd hand-gesture-snake-game
```

---

## 3️⃣ Create Virtual Environment (Optional)

```bash id="7d7wn6"
python -m venv venv
```

Activate virtual environment:

### Windows

```bash id="4t1l2h"
venv\Scripts\activate
```

### Linux/Mac

```bash id="v5bx98"
source venv/bin/activate
```

---

## 4️⃣ Install Dependencies

```bash id="g6chzs"
pip install -r requirements.txt
```

---

# ▶️ Run the Project

```bash id="h3x7ji"
python snakehand.py
```

---

# 🎯 How It Works

## Step 1: Webcam Input

The webcam captures live video frames using OpenCV.

## Step 2: Hand Detection

MediaPipe detects hand landmarks and tracks finger positions.

## Step 3: Gesture Analysis

The system calculates the position difference between:

* Thumb Tip
* Index Finger Tip

## Step 4: Direction Detection

Based on finger movement:

* Right → Snake moves right
* Left → Snake moves left
* Up → Snake moves up
* Down → Snake moves down

## Step 5: Game Rendering

Pygame updates:

* Snake movement
* Food generation
* Score display
* Collision handling

---

# 🎮 Controls

| Gesture                     | Action     |
| --------------------------- | ---------- |
| Index finger right of thumb | Move Right |
| Index finger left of thumb  | Move Left  |
| Index finger above thumb    | Move Up    |
| Index finger below thumb    | Move Down  |
| Q Key                       | Quit Game  |

---

# 🖥️ Game Interface

The screen is divided into two sections:

## Left Side

* Snake gameplay area
* Score display
* Snake length
* Food rendering

## Right Side

* Live webcam feed
* Hand tracking visualization
* Gesture direction display
* Real-time game statistics

---

# 🧪 Functionalities Implemented

## ✅ Hand Gesture Recognition

Tracks hand landmarks using MediaPipe.

## ✅ Snake Growth Logic

Snake increases in size after consuming food.

## ✅ Collision Detection

Detects:

* Food collision
* Self-collision

## ✅ Infinite Boundary Movement

Snake wraps around screen boundaries.

## ✅ Real-Time Rendering

Continuous gameplay updates using Pygame clock.

---

# 📸 Screenshots



<img width="1294" height="786" alt="Screenshot 2026-05-30 232044" src="https://github.com/user-attachments/assets/5a0adbec-c1f6-4d1b-b85c-007aa26438b8" />


<img width="1305" height="793" alt="Screenshot 2026-05-30 232009" src="https://github.com/user-attachments/assets/a7ed89f9-cebb-46e6-9f73-f0ce49769378" />




```

Example screenshots:

* Gameplay screen
* Hand gesture detection
* Snake growth
* Game over screen

---

# 📈 Future Enhancements

* Difficulty Levels
* Sound Effects
* Multiplayer Support
* Gesture Calibration
* AI-based Dynamic Obstacles
* Mobile Camera Integration
* Voice Commands
* High Score Storage
* Leaderboard System

---

# 🔍 Learning Outcomes

This project helps understand:

* Computer Vision Basics
* Hand Landmark Detection
* Real-Time Video Processing
* Gesture-Based Human Computer Interaction
* Pygame Development
* Event Handling
* Collision Detection Algorithms

---

# 🧠 AI Concepts Used

## Computer Vision

Image processing and live frame analysis.

## Gesture Recognition

Hand landmark tracking and movement interpretation.

## Human-Computer Interaction

Touchless game control using AI.

---

# 🛡️ Error Handling

The project handles:

* Webcam access failure
* Invalid frame capture
* Food overlap generation
* Self-collision conditions

---

# 📄 requirements.txt

```txt id="l26i7d"
opencv-python
mediapipe
pygame
numpy
```

---

# 📋 .gitignore

```gitignore id="t8jjec"
__pycache__/
*.pyc
venv/
env/
.vscode/
```

---

# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

Ritesh Deshmukh

Developed using Python, OpenCV, MediaPipe, and Pygame for AI-powered gesture-controlled gaming.

---

# 🌟 Conclusion

The Hand Gesture Snake Game demonstrates how Artificial Intelligence and Computer Vision can transform traditional gaming experiences into interactive, touchless systems. By integrating real-time hand tracking with game mechanics, this project showcases innovative applications of gesture recognition in entertainment and human-computer interaction.
