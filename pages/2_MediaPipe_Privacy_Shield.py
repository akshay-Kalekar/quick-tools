# pyrefly: ignore [missing-import]
import streamlit as st
# pyrefly: ignore [missing-import]
import cv2
import os
import time
import json


# Resilient MediaPipe Import
try:
    # pyrefly: ignore [missing-import]
    import mediapipe as mp
    MEDIAPIPE_AVAILABLE = True
    mp_face_mesh = mp.solutions.face_mesh
    mp_drawing = mp.solutions.drawing_utils
    mp_drawing_styles = mp.solutions.drawing_styles
except ImportError:
    MEDIAPIPE_AVAILABLE = False

# Set up page configurations
st.set_page_config(
    page_title="MediaPipe Privacy Shield | Quick Tools",
    page_icon="👤",
    layout="wide"
)

# Custom Premium CSS Styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"], .stApp {
        font-family: 'Outfit', sans-serif;
    }

    .title-container {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 50%, #db2777 100%);
        padding: 2.5rem;
        border-radius: 16px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(124, 58, 237, 0.15);
    }
    .title-container h1 {
        color: white !important;
        font-size: 2.75rem !important;
        font-weight: 700 !important;
        margin: 0 !important;
        text-shadow: 0 2px 8px rgba(0,0,0,0.15);
        letter-spacing: -0.02em;
    }
    .title-container p {
        margin-top: 0.75rem !important;
        font-size: 1.15rem !important;
        opacity: 0.95;
        font-weight: 300;
    }

    .status-bubble {
        padding: 0.75rem 1.5rem;
        background: rgba(124, 58, 237, 0.1);
        border: 1px solid rgba(124, 58, 237, 0.3);
        border-radius: 8px;
        font-size: 1.2rem;
        font-weight: 600;
        color: #7c3aed;
        display: inline-block;
        margin-bottom: 1rem;
    }

    .section-title {
        font-size: 1.4rem;
        font-weight: 600;
        margin-top: 1.5rem;
        margin-bottom: 0.75rem;
        border-left: 4px solid #7c3aed;
        padding-left: 10px;
    }

    [data-testid="stFileUploader"] {
        border: 2px dashed rgba(124, 58, 237, 0.4);
        border-radius: 12px;
        background: rgba(124, 58, 237, 0.02);
        padding: 1.5rem;
        transition: all 0.3s ease;
    }
    [data-testid="stFileUploader"]:hover {
        border-color: #4f46e5;
        background: rgba(79, 70, 229, 0.04);
    }

    .stDownloadButton > button {
        background: linear-gradient(90deg, #10b981 0%, #059669 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.75rem 2rem !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        font-size: 1.05rem !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 12px rgba(16, 185, 129, 0.25) !important;
        width: 100% !important;
    }
    .stDownloadButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 18px rgba(16, 185, 129, 0.4) !important;
    }

    .stButton > button {
        background: linear-gradient(90deg, #4f46e5 0%, #7c3aed 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.75rem 2rem !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        font-size: 1.05rem !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 12px rgba(124, 58, 237, 0.25) !important;
        width: 100% !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 18px rgba(124, 58, 237, 0.4) !important;
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# Beautiful Title Card
st.markdown("""
<div class="title-container">
    <h1>👤 MediaPipe Privacy Shield & Emotion/Expression Logger</h1>
    <p>Anonymize faces using real-time censoring and output logs of user activities or facial expressions</p>
</div>
""", unsafe_allow_html=True)

if not MEDIAPIPE_AVAILABLE:
    st.error("""
    **MediaPipe Library is not available in this environment.**
    
    To use this tool:
    1. Ensure you are running **Python 3.12** or lower.
    2. Install requirements using:
       ```bash
       pip install mediapipe
       ```
    3. If using Docker, ensure the image is built with Python 3.12 (`python:3.12-slim`).
    """)
else:
    # Heuristic facial expression classifier
    def classify_expression(landmarks):
        def d(idx1, idx2):
            p1, p2 = landmarks[idx1], landmarks[idx2]
            return ((p1.x - p2.x)**2 + (p1.y - p2.y)**2 + (p1.z - p2.z)**2)**0.5

        # Face width (for normalization)
        face_width = d(33, 263)
        if face_width <= 0:
            face_width = 1.0

        # Eye Aspect Ratios (EAR)
        left_ear = d(159, 145) / max(0.01, d(33, 133))
        right_ear = d(386, 374) / max(0.01, d(362, 263))

        # Mouth Aspect Ratio (MAR)
        mar = d(13, 14) / max(0.01, d(61, 291))

        # Smile score
        lip_center_y = (landmarks[13].y + landmarks[14].y) / 2
        smile_factor = lip_center_y - (landmarks[61].y + landmarks[291].y) / 2
        normalized_smile = smile_factor / face_width

        # Eyebrow vertical distance
        left_brow_height = d(70, 159)
        right_brow_height = d(300, 386)
        avg_brow_height = (left_brow_height + right_brow_height) / 2 / face_width

        # Eyebrow furrow / drop (for anger detection)
        brow_gap = d(107, 336) / face_width
        avg_inner_brow_height = (d(107, 133) + d(336, 362)) / 2 / face_width

        # Classification decision hierarchy
        if left_ear < 0.15 and right_ear < 0.15:
            return "Blinking / Eyes Closed 😌"
        elif left_ear < 0.15 and right_ear >= 0.18:
            return "Winking Left Eye 😉"
        elif right_ear < 0.15 and left_ear >= 0.18:
            return "Winking Right Eye 😉"
        elif mar > 0.20:
            if avg_brow_height > 0.28:
                return "Surprised / Shocked 😲"
            else:
                return "Mouth Open / Talking 😮"
        elif brow_gap < 0.15 and avg_inner_brow_height < 0.19:
            return "Angry 😠"
        elif normalized_smile > 0.015:
            return "Smiling 😊"
        elif normalized_smile < -0.015:
            return "Sad 😢"
        elif avg_brow_height > 0.28:
            return "Eyebrows Raised / Surprised 🤨"
        else:
            return "Neutral / Rested 😐"


    # Image processing function
    def process_single_frame(frame, face_mesh_detector, censor_style, censor_shape, intensity, color_hex, overlay_mesh):
        
        color_hex = color_hex.lstrip('#')
        r, g, b = int(color_hex[0:2], 16), int(color_hex[2:4], 16), int(color_hex[4:6], 16)
        color_bgr = (b, g, r)
        
        ih, iw, ic = frame.shape
        state_detected = "Neutral / Rested 😐"
        
        # Convert BGR to RGB for MediaPipe models
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        if face_mesh_detector:
            results_mesh = face_mesh_detector.process(rgb_frame)
            if results_mesh.multi_face_landmarks:
                face_landmarks = results_mesh.multi_face_landmarks[0]
                
                # Classify facial expressions
                state_detected = classify_expression(face_landmarks.landmark)
                
                # Draw Face Mesh Overlay
                if overlay_mesh:
                    mp_drawing.draw_landmarks(
                        image=frame,
                        landmark_list=face_landmarks,
                        connections=mp_face_mesh.FACEMESH_TESSELATION,
                        landmark_drawing_spec=None,
                        connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_tesselation_style()
                    )
                    mp_drawing.draw_landmarks(
                        image=frame,
                        landmark_list=face_landmarks,
                        connections=mp_face_mesh.FACEMESH_CONTOURS,
                        landmark_drawing_spec=None,
                        connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_contours_style()
                    )
                
                # Censor Face using Mesh Coordinates Bounding Box
                if censor_style != "None":
                    lms = face_landmarks.landmark
                    xmin = min([lm.x for lm in lms])
                    xmax = max([lm.x for lm in lms])
                    ymin = min([lm.y for lm in lms])
                    ymax = max([lm.y for lm in lms])
                    
                    x, y = int(xmin * iw), int(ymin * ih)
                    w, h = int((xmax - xmin) * iw), int((ymax - ymin) * ih)
                    
                    x, y = max(0, x), max(0, y)
                    w, h = min(w, iw - x), min(h, ih - y)
                    
                    if w > 0 and h > 0:
                        if censor_style == "Gaussian Blur":
                            face_roi = frame[y:y+h, x:x+w]
                            if face_roi.size > 0:
                                ksize = intensity
                                if ksize % 2 == 0:
                                    ksize += 1
                                ksize = max(1, ksize)
                                blurred = cv2.GaussianBlur(face_roi, (ksize, ksize), 0)
                                frame[y:y+h, x:x+w] = blurred
                        elif censor_style == "Solid Mask":
                            if censor_shape == "Bounding Box":
                                cv2.rectangle(frame, (x, y), (x+w, y+h), color_bgr, -1)
                            else:
                                center = (x + w // 2, y + h // 2)
                                axes = (w // 2, h // 2)
                                cv2.ellipse(frame, center, axes, 0, 0, 360, color_bgr, -1)
                        elif censor_style == "Pixelated":
                            face_roi = frame[y:y+h, x:x+w]
                            if face_roi.size > 0:
                                pixel_size = max(4, intensity // 4)
                                sh, sw = max(2, h // pixel_size), max(2, w // pixel_size)
                                small = cv2.resize(face_roi, (sw, sh), interpolation=cv2.INTER_LINEAR)
                                pixelated = cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)
                                frame[y:y+h, x:x+w] = pixelated
                                
        return frame, state_detected

    # Configuration columns
    st.markdown('<div class="section-title">Step 1: Configuration & Styling</div>', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        input_source = st.radio("Input Source", options=["Live Webcam Stream (HTML5)", "Webcam Snapshot"])
        
    with col2:
        censor_style = st.selectbox("Censor Style", options=["Gaussian Blur", "Solid Mask", "Pixelated", "None"])
        censor_shape = st.selectbox("Mask Shape", options=["Oval", "Bounding Box"], disabled=(censor_style != "Solid Mask"))
        
    with col3:
        intensity = st.slider("Blur/Pixelation Level", min_value=5, max_value=199, value=51, step=2, disabled=(censor_style not in ["Gaussian Blur", "Pixelated"]))
        censor_color = st.color_picker("Solid Mask Color", value="#000000", disabled=(censor_style != "Solid Mask"))
        
    with col4:
        overlay_mesh = st.checkbox("Overlay Face Mesh (Futuristic Tessellation)", value=True)
        st.markdown("""
        <div style='background: rgba(124, 58, 237, 0.05); border: 1px solid rgba(124, 58, 237, 0.15); border-radius: 8px; padding: 0.75rem; font-size: 0.85rem; line-height: 1.4;'>
            <strong>🤖 Expression Triggers:</strong><br>
            • Neutral / Rested 😐<br>
            • Smiling 😊<br>
            • Sad 😢<br>
            • Angry 😠<br>
            • Blinking / Eyes Closed 😌<br>
            • Winking Left/Right 😉<br>
            • Mouth Open / Talking 😮<br>
            • Eyebrows Raised 🤨 / Surprised 😲
        </div>
        """, unsafe_allow_html=True)

    # ---------------- INPUT: LIVE WEBCAM STREAM (HTML5) ----------------
    if input_source == "Live Webcam Stream (HTML5)":
        st.markdown('<div class="section-title">Step 2: Real-time Camera Analytics</div>', unsafe_allow_html=True)
        
        # Build config JSON to pass to JS iframe
        config = {
            "censorStyle": censor_style,
            "censorShape": censor_shape,
            "intensity": intensity,
            "color": censor_color,
            "overlayMesh": overlay_mesh
        }
        
        # Load custom HTML5 client-side camera application from template file
        template_path = os.path.join(os.path.dirname(__file__), "..", "templates", "webcam_stream.html")
        try:
            with open(template_path, "r", encoding="utf-8") as f:
                html_template = f.read()
            html_code = html_template.replace("CONFIG_PLACEHOLDER", json.dumps(config))
            st.components.v1.html(html_code, height=540, scrolling=False)
        except Exception as e:
            st.error(f"Error loading camera template: {str(e)}")
            
    # ---------------- INPUT: WEBCAM SNAPSHOT ----------------
        st.markdown('<div class="section-title">Step 2: Capture Webcam Frame</div>', unsafe_allow_html=True)
        img_file = st.camera_input("Take a snapshot to process")
        
        if img_file is not None:
            file_bytes = img_file.read()
            import numpy as np
            nparr = np.frombuffer(file_bytes, np.uint8)
            frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if frame is not None:
                with mp_face_mesh.FaceMesh(static_image_mode=True, max_num_faces=1, refine_landmarks=True, min_detection_confidence=0.5) as mesh_det:
                    processed_frame, classified_state = process_single_frame(
                        frame, mesh_det, censor_style, censor_shape, 
                        intensity, censor_color, overlay_mesh
                    )
                    
                    res_col1, res_col2 = st.columns([2, 1])
                    with res_col1:
                        st.markdown('<div class="section-title">Processed Output</div>', unsafe_allow_html=True)
                        st.image(processed_frame, channels="BGR", width="stretch")
                        
                    with res_col2:
                        st.markdown('<div class="section-title">Activity Logs</div>', unsafe_allow_html=True)
                        st.markdown(f"**Detected State:**")
                        st.markdown(f'<div class="status-bubble">{classified_state}</div>', unsafe_allow_html=True)
                        
                        st.text_area(
                            "Event Log Terminal",
                            value=f"[{time.strftime('%H:%M:%S')}] State: {classified_state}\n[{time.strftime('%H:%M:%S')}] Face censor: {censor_style}",
                            height=200
                        )
