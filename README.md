Here is the clean, emoji-free version of your **`README.md`** file:

---

# Smart Photo Booth

An interactive, AI-powered desktop photobooth application built with OpenCV, MediaPipe Tasks API, and Python. Features real-time facial landmark and emotion detection, geometric hand gesture recognition, filter effects, and an automatic countdown photo capture system.

---

## Key Features

* **Emotion & Facial Analytics:** Detects real-time emotions (Happy, Surprised, Focused / Curious, Neutral) using MediaPipe FaceLandmarker blendshapes.
* **Geometric Gesture Recognition:** Custom landmark geometry tracking for instant, high-accuracy recognition without classifier lag:
* **Victory (Peace Sign):** Triggers photo capture countdown.
* **Open Palm:** Cancels active photo countdown.


* **Visual Hand Skeleton:** Real-time 21-node skeletal overlay so you can visually verify tracking quality.
* **Live Filters:** Switch between 5 different filter effects in real time (Normal, B&W, Vintage Sepia, Warm Glow, Cool Cyber).
* **Countdown & Auto Flash:** Dynamic visual timer with simulated screen flash upon photo capture.
* **Auto-saving:** Captures are automatically timestamped and exported directly to the outputs/ folder.

---

## Folder Structure

```text
SMART PHOTOBOOTH/
│
├── assets/
│   ├── face_landmarker.task        # MediaPipe Face Landmarker model
│   └── gesture_recognizer.task     # MediaPipe Gesture model
│
├── outputs/                        # Saved photo captures (.png)
│
├── src/
│   ├── __init__.py
│   ├── camera.py                   # Webcam stream initialization & handling
│   ├── detector.py                 # Face blendshapes, emotion & gesture logic
│   ├── filters.py                  # Custom OpenCV image filters
│   └── overlay.py                  # HUD interface & hand landmark drawing
│
├── config.py                       # Project paths and configuration settings
├── main.py                         # Application entry point & main event loop
├── requirements.txt                # Python dependencies
└── README.md                       # Documentation & setup guide

```

---

## Requirements & Prerequisites

* **Operating System:** Windows 10/11, macOS, or Linux
* **Python Version:** Python 3.9 to 3.11 (Recommended)
* **Hardware:** Built-in or external USB webcam

---

## Setup & Installation Guide

### Step 1: Clone or Open Project

Open VS Code and navigate to your working directory:

```bash
cd "C:\VS CODE\SMART PHOTOBOOTH"

```

### Step 2: Create a Virtual Environment (Optional but Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate on Windows (PowerShell):
.\venv\Scripts\Activate.ps1

# Activate on macOS/Linux:
source venv/bin/activate

```

### Step 3: Install Dependencies

Create a `requirements.txt` file (if you haven't already):

```text
opencv-python
mediapipe
numpy

```

Install packages via pip:

```bash
pip install -r requirements.txt

```

### Step 4: Model Assets Verification

Ensure the required MediaPipe `.task` files exist in your `assets/` directory:

* `assets/face_landmarker.task`
* `assets/gesture_recognizer.task`

---

## How to Run & Controls

Start the photobooth application by running:

```bash
python main.py

```

### Keyboard Shortcuts

| Key | Action |
| --- | --- |
| **F** or **SPACE** | Cycle through live filters |
| **Q** | Exit application |

### Gesture & Pose Triggers

| Action | Trigger Method |
| --- | --- |
| **Start Capture** | Smile wide OR show a Peace Sign (Victory gesture) |
| **Cancel Countdown** | Raise an Open Palm |


Here are the clean, emoji-free PowerShell commands for setting up your environment and downloading the required MediaPipe `.task` model files:

---

### Step 1: Navigate to Project Directory

```powershell
Set-Location "C:\VS CODE\SMART PHOTOBOOTH"

```

---

### Step 2: Download Task Models

```powershell
# Create assets and outputs directories if they do not exist
New-Item -ItemType Directory -Force -Path "assets", "outputs"

# Download Face Landmarker task model
Invoke-WebRequest -Uri "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task" -OutFile "assets\face_landmarker.task"

# Download Gesture Recognizer task model
Invoke-WebRequest -Uri "https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/1/gesture_recognizer.task" -OutFile "assets\gesture_recognizer.task"

```

---

### Step 3: Setup Virtual Environment & Install Dependencies

```powershell
# Create virtual environment
python -m venv venv

# Allow script execution for current user if restricted
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Upgrade pip and install packages
python -m pip install --upgrade pip
pip install opencv-python mediapipe numpy

```

---

### Step 4: Run the Application

```powershell
python main.py

```