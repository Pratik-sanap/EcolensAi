import streamlit as st
from PIL import Image
import io
import os
from gemini import analyze_image_with_gemini
from database import save_analysis

def show_analyze():
    st.markdown("""
        <style>
            .analyze-header {
                color: #1b5e20 !important;
                margin-bottom: 1.5rem;
                font-weight: 600;
            }
            .card-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
                gap: 1.2rem;
                margin-top: 1.5rem;
            }
            .result-card {
                background-color: #f9fbf9 !important;
                border: 1px solid #e1ebe1 !important;
                border-radius: 12px;
                padding: 1.25rem;
                box-shadow: 0 4px 6px rgba(0,0,0,0.02);
                transition: transform 0.2s;
            }
            .result-card:hover {
                transform: translateY(-2px);
                box-shadow: 0 6px 12px rgba(0,0,0,0.05);
            }
            .card-label {
                color: #558b2f !important;
                font-weight: bold;
                font-size: 0.85rem;
                text-transform: uppercase;
                margin-bottom: 0.5rem;
                letter-spacing: 0.5px;
                display: flex;
                align-items: center;
                gap: 0.5rem;
            }
            .card-value {
                color: #1b5e20 !important;
                font-size: 1.1rem;
                font-weight: 600;
                line-height: 1.4;
            }
            .recycle-badge {
                display: inline-block;
                padding: 0.25rem 0.75rem;
                border-radius: 50px;
                font-weight: bold;
                font-size: 0.9rem;
            }
            .badge-yes {
                background-color: #c8e6c9 !important;
                color: #1b5e20 !important;
            }
            .badge-no {
                background-color: #ffcdd2 !important;
                color: #c62828 !important;
            }
            .instructions-container {
                background-color: #ffffff !important;
                border-radius: 12px;
                padding: 1.5rem;
                border: 1px solid #e0e0e0 !important;
                margin-top: 1.5rem;
            }
            .instructions-container p {
                color: #222222 !important;
            }
            .instructions-container h4 {
                font-weight: 600 !important;
            }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("<h2 class='analyze-header'>🔍 Waste Identification & Classification</h2>", unsafe_allow_html=True)
    st.write("Upload an image of your household waste to identify it, check if it's recyclable, and learn how to dispose of it responsibly.")

    # Check API Key state
    api_key_configured = bool(os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or st.session_state.get("custom_api_key"))
    
    if not api_key_configured:
        st.info("💡 **Demo Mode Active**: No Gemini API Key detected. The system will use realistic mock responses. To use actual AI vision, enter your API key in the sidebar.")

    col1, col2 = st.columns([1, 1.2])

    with col1:
        st.subheader("Upload Image")
        uploaded_file = st.file_uploader(
            "Choose a JPG, JPEG, or PNG image...", 
            type=["jpg", "jpeg", "png"],
            help="Take a clear photo of a single waste item for the best results."
        )

        if uploaded_file is not None:
            try:
                # Open image using PIL
                image = Image.open(uploaded_file)
                st.image(image, caption="Uploaded Image Preview", use_container_width=True)
                
                # Analyze button
                analyze_btn = st.button("✨ Analyze Waste Item", type="primary", use_container_width=True)
            except Exception as e:
                st.error(f"Error loading image: {str(e)}. Please upload a valid image file.")
                uploaded_file = None
                analyze_btn = False
        else:
            st.info("Please upload an image to start analysis.")
            analyze_btn = False

    with col2:
        st.subheader("Analysis Results")
        
        if analyze_btn and uploaded_file is not None:
            with st.spinner("EcoSort AI is analyzing the waste item..."):
                # Call analysis
                key_to_use = st.session_state.get("custom_api_key")
                result = analyze_image_with_gemini(image, key_to_use)
                
                if "error" in result:
                    st.error(result["error"])
                else:
                    # Save successful analysis to database
                    save_analysis(uploaded_file.name, result)
                    st.session_state.last_analysis = result
                    st.success("Analysis complete and saved to history!")

        # Display last analysis from session state if it exists
        if st.session_state.get("last_analysis"):
            res = st.session_state.last_analysis
            
            # Recyclability check
            is_recyclable = str(res.get("recyclable", "No")).strip().lower() in ["yes", "y", "true", "recyclable"]
            recycle_badge_class = "badge-yes" if is_recyclable else "badge-no"
            recycle_text = "Recyclable" if is_recyclable else "Non-Recyclable"
            
            # Display item name, category, and recyclability badge
            st.markdown(f"""
                <div style="background-color: #f1f8e9 !important; padding: 1rem !important; border-radius: 8px !important; margin-bottom: 1rem !important; border: 1px solid #d0e7b5 !important;">
                    <h3 style="margin: 0 !important; color: #1b5e20 !important; font-weight: 700 !important;">🏷️ {res.get('waste_name', 'Unknown Item')}</h3>
                    <div style="margin-top: 0.5rem !important; display: flex !important; gap: 10px !important; align-items: center !important;">
                        <span style="font-weight: 600 !important; color: #33691e !important;">Category: {res.get('category', 'General')}</span>
                        <span class="recycle-badge {recycle_badge_class}" style="display: inline-block !important;">{recycle_text}</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)

            # Modern Grid Layout for details
            st.markdown(f"""
                <div class="card-grid">
                    <div class="result-card">
                        <div class="card-label">⏳ Decomposition Time</div>
                        <div class="card-value">{res.get('decomposition_time', 'Unknown')}</div>
                    </div>
                    <div class="result-card">
                        <div class="card-label">🎯 Confidence Score</div>
                        <div class="card-value">{res.get('confidence', 0)}%</div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
                <div class="instructions-container">
                    <h4 style="margin-top: 0 !important; color: #2e7d32 !important; font-weight: 600 !important;">🚮 Proper Disposal Method</h4>
                    <p style="color: #222222 !important; line-height: 1.5;">{res.get('disposal_method', 'No specific disposal instructions.')}</p>
                </div>
                
                <div class="instructions-container">
                    <h4 style="margin-top: 0 !important; color: #c62828 !important; font-weight: 600 !important;">🌍 Environmental Impact</h4>
                    <p style="color: #222222 !important; line-height: 1.5;">{res.get('impact', 'No impact explanation.')}</p>
                </div>

                <div class="instructions-container">
                    <h4 style="margin-top: 0 !important; color: #1565c0 !important; font-weight: 600 !important;">💡 Sustainability Tips</h4>
                    <p style="color: #222222 !important; line-height: 1.5;">{res.get('tips', 'No sustainability tips.')}</p>
                </div>
            """, unsafe_allow_html=True)
            
        else:
            if not analyze_btn:
                st.write("Results will appear here after you upload and analyze an image.")
