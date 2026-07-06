# 🛠️ Quick Tools

A lightweight, local, and developer-friendly web application designed to run simple, offline utility tasks. Built with **Streamlit** for rapid UI building and **OpenCV** for fast media processing.

---

## 📸 1. Video-to-Images (Frame Extractor)

The first tool in our suite is a high-performance **Video Frame Extractor**. It allows you to upload video files and slice them into image frames with granular controls.

### Features
* **Flexible Slicing Modes**:
  * **Interval-based**: Extract every $N$ frames (e.g., every 30th frame).
  * **Time-based (FPS)**: Extract a specific number of frames per second of video time.
  * **Count-based**: Target an exact number of total frames distributed evenly across the video.
* **Cropping / Range Slicing**: Define a custom start and end time (timestamps) to extract frames only from a specific segment.
* **Output Configuration**: Choose between JPEG and PNG formats, with configurable JPEG quality.
* **Interactive Previews**: View a grid of extracted thumbnails before saving.
* **ZIP Archive Download**: Export and download all extracted frames instantly as a compressed ZIP file.
* **Completely Offline**: Running locally means no files are uploaded to the cloud, securing your sensitive video assets.

---

## 👤 2. MediaPipe Privacy Shield & Action Logger

An AI-driven privacy filter and movement logger that dynamically detects faces, covers them with highly customizable censors, and tracks user activity.

### Features
* **Double Input Modes**:
  * **Webcam Snapshot**: Capture live webcam images directly from the browser, blur/mask the face, and log the current posture.
  * **Video File Upload**: Upload a video, run frame-by-frame processing with a live rendering window, and export output logs.
* **Custom Censoring Options**:
  * *Styles*: Gaussian Blur, Solid Mask, or Neon Pixelation.
  * *Shapes*: Oval or Bounding Box.
  * *Color Pickers*: Set custom hex colors for the solid masks.
  * *Intensity Sliders*: Granular control over blur and pixel sizes.
* **Pose Detection Skeleton Overlay**: Optional toggle to draw skeleton joints and connecting limbs in real-time.
* **Smart Posture Classification Heuristics**:
  * Detects when the user is raising their left hand, right hand, or both hands.
  * Classifies poses such as T-Pose, Hands on Hips, and leaning left/right.
* **Timeline Exporting**: Tracks frame-by-frame activities and lists state transitions. Provides download buttons for both:
  * The censored/processed output MP4 video.
  * The chronological state transition log as a CSV.

---

## 🚀 Getting Started

### Option A: Local Python Environment (Recommended)

> [!NOTE]
> MediaPipe requires **Python 3.12 or lower**. Ensure your virtual environment is created with Python 3.12.

1. **Clone & Navigate** to the workspace:
   ```bash
   cd /Users/akshay/project/quick-tools
   ```

2. **Set up a Virtual Environment (Python 3.12)**:
   ```bash
   python3.12 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Streamlit App**:
   ```bash
   streamlit run app.py
   ```
   Open your browser to `http://localhost:8501` to use the tools.

### Option B: Run via Docker / Docker Compose

We provide a pre-configured Docker Compose deployment that maps ports correctly:

1. **Start the Application**:
   ```bash
   docker compose up --build
   ```
   This will automatically build the container (using `python:3.12-slim`) and start the Streamlit server on port `8501`.

2. **Access the Application**:
   Open `http://localhost:8501` in your browser.

---

## 🎨 Tech Stack
* **Framework**: Streamlit (Python)
* **Video/Image Processing**: OpenCV (`opencv-python-headless`)
* **AI & Pose Extraction**: Google MediaPipe (`mediapipe`)
* **Styling**: Streamlit Containers & Custom CSS

