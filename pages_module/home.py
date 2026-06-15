import streamlit as st

def show_home():
    # CSS styling for landing page
    st.markdown("""
        <style>
            .hero-section {
                background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%) !important;
                padding: 3rem 2rem;
                border-radius: 16px;
                text-align: center;
                margin-bottom: 2.5rem;
                border: 1px solid #a5d6a7 !important;
            }
            .hero-title {
                color: #1b5e20 !important;
                font-family: 'Outfit', sans-serif;
                font-size: 2.8rem;
                font-weight: 700;
                margin-bottom: 0.5rem;
            }
            .hero-subtitle {
                color: #2e7d32 !important;
                font-size: 1.25rem;
                margin-bottom: 1.5rem;
                max-width: 800px;
                margin-left: auto;
                margin-right: auto;
                line-height: 1.6;
            }
            .sdg-badge {
                background-color: #e51c23 !important;
                color: white !important;
                padding: 0.4rem 1rem;
                border-radius: 50px;
                font-weight: bold;
                display: inline-block;
                margin-bottom: 1.5rem;
                font-size: 0.9rem;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            .section-title {
                color: #1b5e20 !important;
                font-weight: 600;
                margin-bottom: 1.5rem;
                text-align: center;
            }
            .feature-card {
                background-color: #ffffff !important;
                padding: 2rem;
                border-radius: 12px;
                border-left: 5px solid #4caf50 !important;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
                transition: transform 0.2s, box-shadow 0.2s;
                height: 100%;
                margin-bottom: 1rem;
            }
            .feature-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
            }
            .feature-icon {
                font-size: 2.5rem;
                margin-bottom: 1rem;
            }
            .feature-title {
                color: #2e7d32 !important;
                font-size: 1.2rem;
                font-weight: 600;
                margin-bottom: 0.5rem;
            }
            .feature-desc {
                color: #222222 !important;
                font-size: 0.95rem;
                line-height: 1.5;
            }
        </style>
    """, unsafe_allow_html=True)

    # Hero Section
    st.markdown("""
        <div class="hero-section">
            <span class="sdg-badge">UN SDG 12: Responsible Consumption</span>
            <div class="hero-title">🌱 EcoSort AI</div>
            <div class="hero-subtitle">
                Empowering communities to categorize waste effectively and responsibly. Upload an image of any waste item, and let our Gemini-powered AI guide you on the best disposal methods, recycling eligibility, and environmental impacts.
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Call-to-action button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🚀 Start Sorting Now", use_container_width=True, type="primary"):
            st.session_state.page = "Analyze Waste"
            st.rerun()

    st.write("---")

    # Feature Cards Section
    st.markdown("<h2 class='section-title'>Key Features & Capabilities</h2>", unsafe_allow_html=True)

    fcol1, fcol2, fcol3 = st.columns(3)

    with fcol1:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">📸</div>
                <div class="feature-title">AI Waste Classifier</div>
                <div class="feature-desc">
                    Leverage advanced Google Gemini Vision models to instantly analyze household waste items and categorize them with high accuracy.
                </div>
            </div>
        """, unsafe_allow_html=True)

    with fcol2:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">♻️</div>
                <div class="feature-title">Disposal Insights</div>
                <div class="feature-desc">
                    Receive clear instructions on recycling, environmental impacts, and actionable tips to minimize waste generation at home.
                </div>
            </div>
        """, unsafe_allow_html=True)

    with fcol3:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">📊</div>
                <div class="feature-title">History & Analytics</div>
                <div class="feature-desc">
                    Keep a history of your discarded items. Visualize your household's ecological footprint and recyclability rates through custom dashboards.
                </div>
            </div>
        """, unsafe_allow_html=True)
