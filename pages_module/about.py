import streamlit as st

def show_about():
    st.markdown("""
        <style>
            .about-header {
                color: #1b5e20 !important;
                margin-bottom: 1.5rem;
                font-weight: 600;
            }
            .tech-badge {
                display: inline-block;
                background-color: #f1f8e9 !important;
                color: #2e7d32 !important;
                border: 1px solid #c8e6c9 !important;
                padding: 0.3rem 0.8rem;
                border-radius: 4px;
                margin: 0.2rem;
                font-weight: 500;
                font-size: 0.9rem;
            }
            .sdg-section {
                border-left: 5px solid #e51c23 !important;
                padding-left: 1.5rem;
                margin-bottom: 2rem;
            }
            .about-card {
                background: #ffffff !important;
                border: 1px solid #e0e0e0 !important;
                border-radius: 12px;
                padding: 1.5rem;
                margin-bottom: 1.5rem;
                box-shadow: 0 4px 6px rgba(0,0,0,0.02);
            }
            /* Enforce body text colors within sections */
            .sdg-section p, .about-card p, .about-card li {
                color: #222222 !important;
            }
            .about-card h4 {
                color: #2e7d32 !important;
                font-weight: 600;
            }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("<h2 class='about-header'>ℹ️ About EcoSort AI</h2>", unsafe_allow_html=True)

    # SDG 12 Info
    st.markdown("""
        <div class="sdg-section">
            <h3 style="color: #e51c23; margin-top: 0;">Sustainable Development Goal 12</h3>
            <p style="font-size: 1.05rem; line-height: 1.6;">
                UN SDG 12 targets <strong>Responsible Consumption and Production</strong>. Achieving economic growth and sustainable development requires that we urgently reduce our ecological footprint by changing the way we produce and consume goods and resources. Encouraging proper waste classification and recycling is a major pillar of this goal.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Project Objectives
    st.markdown("""
        <div class="about-card">
            <h4 style="color: #2e7d32; margin-top: 0;">🎯 Project Objective</h4>
            <p style="line-height: 1.5; color: #333;">
                EcoSort AI is designed as an interactive waste segregation helper. By combining modern AI image recognition (using Google Gemini) with accessible guidelines, the app removes guesswork about recyclability, giving individuals immediate actionable instructions on waste sorting.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Tech Stack
    st.markdown("""
        <div class="about-card">
            <h4 style="color: #2e7d32; margin-top: 0;">💻 Technologies Used</h4>
            <div style="margin-top: 0.5rem;">
                <span class="tech-badge">Python 3.9+</span>
                <span class="tech-badge">Streamlit (UI Framework)</span>
                <span class="tech-badge">Google Gemini 1.5 Flash API (Multimodal Vision)</span>
                <span class="tech-badge">SQLite3 (Local Database)</span>
                <span class="tech-badge">Plotly Express (Analytics charts)</span>
                <span class="tech-badge">Pillow (Image Processing)</span>
                <span class="tech-badge">Pandas (Data manipulation)</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Future Scope
    st.markdown("""
        <div class="about-card">
            <h4 style="color: #2e7d32; margin-top: 0;">🚀 Future Scope</h4>
            <ul style="line-height: 1.6; color: #333; margin-bottom: 0;">
                <li><strong>Local Municipal Integration:</strong> Link with county or city collection schedules to alert users of pickup days for specific waste categories.</li>
                <li><strong>Barcode Scanning:</strong> Scan product barcodes to pull precise, manufacturer-registered recycling guides immediately.</li>
                <li><strong>Gamification & Community Leaderboards:</strong> Earn badges and track community-wide carbon offset values or recycling streaks to boost engagement.</li>
                <li><strong>Mobile App:</strong> Build a dedicated React Native companion app for seamless camera access on smartphones.</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)
