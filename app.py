import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables if a .env file exists
load_dotenv()

# Import local modules
from database import init_db
from pages_module.home import show_home
from pages_module.analyze import show_analyze
from pages_module.history import show_history
from pages_module.dashboard import show_dashboard
from pages_module.about import show_about

# Initialize SQLite database
init_db()

# Streamlit App Configurations
st.set_page_config(
    page_title="EcoSort AI - Smart Waste Sorting Helper",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Global CSS for Green and White Theme (Enforces readable light mode)
st.markdown("""
    <style>
        /* Main background and font settings */
        .stApp {
            background-color: #fcfdfc !important;
            color: #111111 !important;
        }
        /* Enforce dark text color only for standard paragraphs and list items */
        .stApp p, .stApp li, .stApp label {
            color: #222222 !important;
        }
        /* Style Streamlit headers */
        h1, h2, h3, h4, h5, h6, .stApp h1, .stApp h2, .stApp h3 {
            color: #1b5e20 !important;
            font-family: 'Outfit', sans-serif;
            font-weight: 600;
        }
        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background-color: #f1f8e9 !important;
            border-right: 1px solid #d0e7b5;
        }
        [data-testid="stSidebar"] p, 
        [data-testid="stSidebar"] span, 
        [data-testid="stSidebar"] h1, 
        [data-testid="stSidebar"] h2, 
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] label {
            color: #1b5e20 !important;
        }
        /* Customize buttons */
        div.stButton > button {
            background-color: #4e9f3d !important;
            color: white !important;
            border-radius: 8px;
            border: none;
            padding: 0.5rem 1rem;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        div.stButton > button:hover {
            background-color: #1e5128 !important;
            color: #e8f5e9 !important;
            box-shadow: 0 4px 12px rgba(78, 159, 61, 0.3);
        }
        /* Customize Download buttons (white background and green border idle, dark green on hover) */
        div.stDownloadButton > button {
            background-color: #ffffff !important;
            color: #1b5e20 !important;
            border: 2px solid #1b5e20 !important;
            border-radius: 8px;
            padding: 0.5rem 1rem;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        div.stDownloadButton > button:hover {
            background-color: #1b5e20 !important;
            color: #ffffff !important;
            box-shadow: 0 4px 12px rgba(27, 94, 32, 0.2) !important;
            border: 2px solid #1b5e20 !important;
        }
        /* Primary buttons */
        div.stButton > button[kind="primary"] {
            background-color: #1b5e20 !important;
            color: white !important;
        }
        div.stButton > button[kind="primary"]:hover {
            background-color: #113f14 !important;
        }
    </style>
""", unsafe_allow_html=True)

# Initialize Session State
if "page" not in st.session_state:
    st.session_state.page = "Home"
if "custom_api_key" not in st.session_state:
    st.session_state.custom_api_key = ""
if "last_analysis" not in st.session_state:
    st.session_state.last_analysis = None

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.markdown("""
        <div style="text-align: center; margin-bottom: 2rem;">
            <h1 style="font-size: 2rem; color: #1b5e20; margin-bottom: 0;">🌱 EcoSort AI</h1>
            <p style="color: #558b2f; font-size: 0.9rem; margin-top: 0.2rem;">Smart Waste Sorting Assistant</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Navigation Buttons (Stylized List)
    st.markdown("### 🧭 Navigation")
    
    pages = {
        "Home": "🏠 Home",
        "Analyze Waste": "🔍 Analyze Waste",
        "History": "📜 History Log",
        "Dashboard": "📊 Dashboard",
        "About": "ℹ️ About EcoSort"
    }
    
    # We update session state based on navigation click
    for page_id, label in pages.items():
        if st.button(label, use_container_width=True, type="secondary" if st.session_state.page != page_id else "primary"):
            st.session_state.page = page_id
            st.rerun()
            
    st.markdown("---")
    
    # Gemini API Key Setup section in sidebar
    st.markdown("### 🔑 API Configuration")
    
    env_key_exists = bool(os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"))
    
    if env_key_exists:
        st.success("✅ System API Key active")
    else:
        st.warning("⚠️ Using Mock mode")
        
    custom_key = st.text_input(
        "Enter Google Gemini API Key:",
        value=st.session_state.custom_api_key,
        type="password",
        help="Paste your API key here to enable live Gemini analysis. Get one from Google AI Studio."
    )
    
    if custom_key != st.session_state.custom_api_key:
        st.session_state.custom_api_key = custom_key
        st.rerun()

# --- MAIN ROUTER ---
if st.session_state.page == "Home":
    show_home()
elif st.session_state.page == "Analyze Waste":
    show_analyze()
elif st.session_state.page == "History":
    show_history()
elif st.session_state.page == "Dashboard":
    show_dashboard()
elif st.session_state.page == "About":
    show_about()

# Footer
st.markdown("""
    <div style="text-align: center; margin-top: 3rem; padding: 1.5rem; color: #777; font-size: 0.85rem; border-top: 1px solid #eaeaea;">
        EcoSort AI — Designed to support UN Sustainable Development Goal 12. Built with Python & Streamlit.
    </div>
""", unsafe_allow_html=True)
