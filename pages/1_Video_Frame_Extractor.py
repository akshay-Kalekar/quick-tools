import streamlit as st
import cv2
import os
import tempfile
import io
import zipfile
import time

# Set up page configurations
st.set_page_config(
    page_title="Video Frame Extractor | Quick Tools",
    page_icon="📹",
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

    .meta-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
        gap: 1.25rem;
        margin: 1.5rem 0;
    }
    .meta-card {
        background: rgba(128, 128, 128, 0.08);
        border: 1px solid rgba(128, 128, 128, 0.15);
        border-radius: 12px;
        padding: 1.25rem;
        text-align: center;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.02);
    }
    .meta-card:hover {
        transform: translateY(-3px);
        border-color: rgba(124, 58, 237, 0.4);
        box-shadow: 0 8px 16px rgba(124, 58, 237, 0.08);
    }
    .meta-label {
        font-size: 0.8rem;
        font-weight: 600;
        opacity: 0.6;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.5rem;
    }
    .meta-val {
        font-size: 1.5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #4f46e5, #7c3aed);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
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
    <h1>📹 Video to Images Frame Extractor</h1>
    <p>Convert and extract high-quality image frames from any local video file using OpenCV</p>
</div>
""", unsafe_allow_html=True)

# Upload Section
st.markdown('<div class="section-title">Step 1: Upload Video</div>', unsafe_allow_html=True)
uploaded_file = st.file_uploader(
    "Choose a video file...",
    type=["mp4", "mov", "avi", "mkv", "webm"],
    key="video_extractor_page_uploader",
    help="Supports standard video formats (MP4, MOV, AVI, MKV, WebM)."
)

if uploaded_file is not None:
    # Create temp file so OpenCV can read the video
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as temp_file:
        temp_file.write(uploaded_file.read())
        temp_path = temp_file.name
        
    try:
        # Open Video with OpenCV
        cap = cv2.VideoCapture(temp_path)
        if not cap.isOpened():
            st.error("Error: Could not open the video file. It may be corrupted or in an unsupported codec format.")
        else:
            # Retrieve Video Metadata
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = cap.get(cv2.CAP_PROP_FPS)
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            
            if fps <= 0:
                fps = 30.0
            
            duration = total_frames / fps
            
            # Display beautiful Metadata cards
            st.markdown(f"""
            <div class="meta-grid">
                <div class="meta-card">
                    <div class="meta-label">Resolution</div>
                    <div class="meta-val">{width} × {height}</div>
                </div>
                <div class="meta-card">
                    <div class="meta-label">Duration</div>
                    <div class="meta-val">{duration:.2f}s</div>
                </div>
                <div class="meta-card">
                    <div class="meta-label">Frame Rate</div>
                    <div class="meta-val">{fps:.2f} FPS</div>
                </div>
                <div class="meta-card">
                    <div class="meta-label">Total Frames</div>
                    <div class="meta-val">{total_frames:,}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Slicing Parameters
            st.markdown('<div class="section-title">Step 2: Configuration & Slicing Mode</div>', unsafe_allow_html=True)
            
            # Columns for controls
            col1, col2, col3 = st.columns(3)
            
            with col1:
                slice_mode = st.selectbox(
                    "Extraction Mode",
                    options=[
                        "Every N Frames (Interval)",
                        "Frames Per Second (FPS)",
                        "Target Total Frame Count (Evenly Spaced)"
                    ],
                    help="Choose how the frames will be sampled from the video."
                )
                
            with col2:
                if slice_mode == "Every N Frames (Interval)":
                    n_frames = st.number_input(
                        "Extract Every N-th Frame",
                        min_value=1,
                        max_value=total_frames,
                        value=min(30, max(1, total_frames // 10)),
                        step=1,
                        help="e.g. 30 means extract frame 0, 30, 60, 90..."
                    )
                elif slice_mode == "Frames Per Second (FPS)":
                    fps_value = st.number_input(
                        "Target Frame Rate (Frames/Sec)",
                        min_value=0.01,
                        max_value=float(fps),
                        value=1.0,
                        step=0.5,
                        help="e.g. 1.0 means extract 1 frame for every second of video duration."
                    )
                else:  # Total count
                    target_count = st.number_input(
                        "Target Number of Frames",
                        min_value=1,
                        max_value=min(1000, total_frames),
                        value=min(10, total_frames),
                        step=1,
                        help="Extracts exactly this number of frames evenly spread across the range."
                    )
                    
            with col3:
                img_format = st.selectbox("Image Export Format", options=["JPEG", "PNG"])
                if img_format == "JPEG":
                    jpeg_quality = st.slider("JPEG Quality", min_value=10, max_value=100, value=90)
                else:
                    jpeg_quality = 100
            
            # Range Trimming (Optional Expandable)
            with st.expander("✂️ Range Trimming / Crop Video Duration (Optional)"):
                trim_range = st.slider(
                    "Select start and end time range (seconds)",
                    min_value=0.0,
                    max_value=float(duration),
                    value=(0.0, float(duration)),
                    step=0.1
                )
                start_sec, end_sec = trim_range
                st.info(f"Extracting frames between {start_sec:.1f}s and {end_sec:.1f}s (Duration: {end_sec - start_sec:.1f}s)")
            
            # Calculate Target Indices
            start_frame = int(start_sec * fps)
            end_frame = min(total_frames, int(end_sec * fps))
            
            if slice_mode == "Every N Frames (Interval)":
                target_indices = list(range(start_frame, end_frame, n_frames))
            elif slice_mode == "Frames Per Second (FPS)":
                step = fps / fps_value
                target_indices = []
                curr = float(start_frame)
                while curr < end_frame:
                    target_indices.append(int(curr))
                    curr += step
            else: # Target count
                if target_count == 1:
                    target_indices = [start_frame]
                else:
                    step = (end_frame - 1 - start_frame) / (target_count - 1)
                    target_indices = [int(start_frame + i * step) for i in range(target_count)]
            
            # Prevent empty index list
            target_indices = sorted(list(set(target_indices)))
            target_indices = [idx for idx in target_indices if idx < total_frames]
            
            st.markdown(f"**Selected Settings will extract `{len(target_indices)}` frames.**")
            
            # Run Extraction Trigger
            st.markdown('<div class="section-title">Step 3: Extract and Download</div>', unsafe_allow_html=True)
            
            if st.button("⚡ Extract Frames"):
                extracted_frames = []
                
                # Streamlit progress controls
                progress_text = "Processing video frames... Please wait."
                progress_bar = st.progress(0.0, text=progress_text)
                
                start_time = time.time()
                
                success_count = 0
                for i, idx in enumerate(target_indices):
                    # Seek to frame
                    cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
                    ret, frame = cap.read()
                    if not ret:
                        continue
                    
                    # Keep frame in BGR format for OpenCV encoding
                    extracted_frames.append((idx, frame))
                    
                    # Update progress bar
                    percent = (i + 1) / len(target_indices)
                    progress_bar.progress(percent, text=f"Extracted {i+1}/{len(target_indices)} frames...")
                    success_count += 1
                
                elapsed = time.time() - start_time
                progress_bar.empty()
                
                if success_count == 0:
                    st.error("Could not extract any frames. Please double check settings.")
                else:
                    st.success(f"Successfully extracted {success_count} frames in {elapsed:.2f} seconds!")
                    
                    # Save frames in session state so page reloads don't discard them immediately
                    st.session_state["extracted_frames"] = extracted_frames
                    st.session_state["img_format"] = img_format
                    st.session_state["jpeg_quality"] = jpeg_quality
                    
        cap.release()
        
    except Exception as e:
        st.error(f"An error occurred while processing the video: {str(e)}")
    finally:
        # Clean up temp file
        if 'temp_path' in locals() and os.path.exists(temp_path):
            os.remove(temp_path)

# Show results if they exist in session state
if "extracted_frames" in st.session_state and len(st.session_state["extracted_frames"]) > 0:
    extracted = st.session_state["extracted_frames"]
    fmt = st.session_state["img_format"]
    qual = st.session_state["jpeg_quality"]
    
    st.markdown('<div class="section-title">Extracted Frame Preview</div>', unsafe_allow_html=True)
    
    # Display preview gallery of first 16 frames
    preview_limit = 16
    preview_list = extracted[:preview_limit]
    
    if len(extracted) > preview_limit:
        st.info(f"💡 Showing preview of the first {preview_limit} frames. Download the ZIP file below to get all {len(extracted)} frames.")
        
    cols = st.columns(4)
    for idx, (frame_num, frame_arr) in enumerate(preview_list):
        with cols[idx % 4]:
            st.image(
                frame_arr, 
                channels="BGR",
                width="stretch",
                caption=f"Frame #{frame_num}"
            )
            
    # Generate ZIP file in-memory
    st.markdown('<div class="section-title">Download All Frames</div>', unsafe_allow_html=True)
    
    with st.spinner("Bundling frames into ZIP archive..."):
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
            for frame_num, frame_arr in extracted:
                if fmt == "JPEG":
                    success, encoded_img = cv2.imencode('.jpg', frame_arr, [int(cv2.IMWRITE_JPEG_QUALITY), qual])
                    filename = f"frame_{frame_num:06d}.jpg"
                else:
                    success, encoded_img = cv2.imencode('.png', frame_arr)
                    filename = f"frame_{frame_num:06d}.png"
                
                if success:
                    zip_file.writestr(filename, encoded_img.tobytes())
        
        zip_data = zip_buffer.getvalue()
        
    st.download_button(
        label="📥 Download Extracted Frames (ZIP)",
        data=zip_data,
        file_name=f"extracted_frames_{int(time.time())}.zip",
        mime="application/zip"
    )
