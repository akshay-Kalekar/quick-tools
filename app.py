import streamlit as st

# Set up page configurations
st.set_page_config(
    page_title="Quick Tools Portal",
    page_icon="⚡",
    layout="wide"
)

# Custom Premium CSS Styling for Landing Page
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"], .stApp {
        font-family: 'Outfit', sans-serif;
    }

    /* Main gradient title container */
    .title-container {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 50%, #db2777 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 2.5rem;
        box-shadow: 0 10px 30px rgba(124, 58, 237, 0.2);
    }
    .title-container h1 {
        color: white !important;
        font-size: 3.25rem !important;
        font-weight: 700 !important;
        margin: 0 !important;
        text-shadow: 0 2px 10px rgba(0,0,0,0.15);
        letter-spacing: -0.03em;
    }
    .title-container p {
        margin-top: 1rem !important;
        font-size: 1.25rem !important;
        opacity: 0.95;
        font-weight: 300;
    }

    /* Custom grid cards for landing page */
    .dashboard-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
        gap: 2rem;
        margin: 2rem 0;
    }
    .dashboard-card {
        background: rgba(128, 128, 128, 0.06);
        border: 1px solid rgba(128, 128, 128, 0.15);
        border-radius: 16px;
        padding: 2rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.02);
    }
    .dashboard-card:hover {
        transform: translateY(-5px);
        border-color: rgba(124, 58, 237, 0.5);
        box-shadow: 0 12px 24px rgba(124, 58, 237, 0.12);
        background: rgba(124, 58, 237, 0.02);
    }
    .card-icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }
    .card-title {
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 0.75rem;
    }
    .card-title-link {
        background: linear-gradient(90deg, #4f46e5, #7c3aed);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .card-desc {
        font-size: 0.95rem;
        opacity: 0.85;
        line-height: 1.5;
        margin-bottom: 1rem;
    }

    /* Privacy card styling */
    .privacy-card {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.05) 0%, rgba(5, 150, 105, 0.05) 100%);
        border: 1px solid rgba(16, 185, 129, 0.2);
        border-radius: 16px;
        padding: 2rem;
        margin-top: 3rem;
        text-align: center;
    }
    .privacy-title {
        font-size: 1.3rem;
        font-weight: 600;
        color: #10b981;
        margin-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Main Title Card
st.markdown("""
<div class="title-container">
    <h1>⚡ Local Quick Tools Portal</h1>
    <p>A fast, offline, and lightweight suite of developer utility tools</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
### Available Utilities
Select a tool from the sidebar navigation to get started, or explore the features below:
""")

# Dashboard Grid Cards
st.markdown("""
<div class="dashboard-grid">
    <div class="dashboard-card">
        <div class="card-icon">📹</div>
        <div class="card-title"><span class="card-title-link">Video Frame Extractor</span></div>
        <div class="card-desc">
            Slices local video files into distinct image frames. Features multiple extraction modes (Interval-based, FPS-based, and exact count limits), range duration trimming, and in-memory ZIP package compiling.
        </div>
        <div style='font-size: 0.85rem; opacity: 0.6;'>
            <strong>Features:</strong> MP4/MOV/WebM support • JPEG/PNG outputs • ZIP downloads
        </div>
    </div>
    
    <div class="dashboard-card">
        <div class="card-icon">👤</div>
        <div class="card-title"><span class="card-title-link">MediaPipe Privacy Shield</span></div>
        <div class="card-desc">
            AI-driven anonymizer that detects faces and applies live privacy filters (Gaussian blur, color boxes, neon pixelation). Evaluates upper-body landmarks to log gestures and postures (hand raises, leaning, T-Pose) with CSV timeline exports.
        </div>
        <div style='font-size: 0.85rem; opacity: 0.6;'>
            <strong>Features:</strong> Webcam support • Video processing • CSV event logging
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Privacy Assurances Card
st.markdown("""
<div class="privacy-card">
    <div class="privacy-title">🔒 100% Client-Side & Secure</div>
    <div style='font-size: 0.95rem; opacity: 0.9; max-width: 800px; margin: 0 auto; line-height: 1.5;'>
        All utilities run completely offline within your local environment. Camera streams, snapshots, and uploaded video files are processed strictly in-memory inside the container. No data or media is ever transmitted over the network.
    </div>
</div>
""", unsafe_allow_html=True)
