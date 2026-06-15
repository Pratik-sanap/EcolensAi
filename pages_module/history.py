import streamlit as st
import pandas as pd
from database import get_all_history, clear_history

def show_history():
    st.markdown("""
        <style>
            .history-header {
                color: #1b5e20 !important;
                margin-bottom: 1.5rem;
                font-weight: 600;
            }
            .detail-box {
                background-color: #f1f8e9 !important;
                border: 1px solid #d0e7b5 !important;
                padding: 1.5rem;
                border-radius: 12px;
                margin-bottom: 1.5rem;
            }
            .detail-box h3 {
                color: #1b5e20 !important;
                font-weight: 700 !important;
            }
            .detail-box p, .detail-box strong {
                color: #222222 !important;
            }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("<h2 class='history-header'>📜 Sorting History Log</h2>", unsafe_allow_html=True)
    st.write("Browse all your previously classified items, filter by keywords, or download your history as a CSV file.")

    history_data = get_all_history()

    if not history_data:
        st.info("No classification history found. Head over to the 'Analyze Waste' tab to analyze your first item!")
        return

    # Convert to pandas DataFrame for easy searching, filtering, and exporting
    df = pd.DataFrame(history_data)
    
    # Rename columns for display purposes
    df_display = df[[
        "timestamp", "waste_name", "category", "recyclable", 
        "decomposition_time", "confidence", "image_name"
    ]].copy()
    df_display.columns = [
        "Date & Time", "Waste Item Name", "Category", "Recyclable", 
        "Decomposition Time", "Confidence (%)", "Image File Name"
    ]

    # Search Bar
    search_query = st.text_input("🔍 Search History", "", placeholder="Search by name, category, or recyclable status...")

    if search_query:
        # Filter rows matching query in Waste Item Name or Category
        mask = df_display["Waste Item Name"].str.contains(search_query, case=False, na=False) | \
               df_display["Category"].str.contains(search_query, case=False, na=False) | \
               df_display["Recyclable"].str.contains(search_query, case=False, na=False)
        df_filtered = df_display[mask]
        original_filtered = df[df["waste_name"].str.contains(search_query, case=False, na=False) | 
                              df["category"].str.contains(search_query, case=False, na=False) | 
                              df["recyclable"].str.contains(search_query, case=False, na=False)]
    else:
        df_filtered = df_display
        original_filtered = df

    # Actions: Download and Clear
    col1, col2 = st.columns([4, 1])
    with col1:
        # Convert filtered DataFrame to CSV
        csv = df_filtered.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Search Results as CSV",
            data=csv,
            file_name='ecosort_waste_history.csv',
            mime='text/csv',
        )
    with col2:
        # Dangerous action - require checkbox confirmation
        confirm_clear = st.checkbox("Confirm clear log")
        if st.button("🗑️ Clear History", type="secondary", disabled=not confirm_clear, use_container_width=True):
            clear_history()
            st.success("History cleared successfully!")
            st.rerun()

    # Display data table
    st.dataframe(df_filtered, use_container_width=True, hide_index=True)

    # Detailed item viewer
    st.write("---")
    st.subheader("🔎 Detail Viewer")
    st.write("Select an item from the history dropdown to view full details and eco-tips.")

    # Create selection list
    item_options = [f"{row['timestamp']} - {row['waste_name']} ({row['category']})" for _, row in original_filtered.iterrows()]
    
    if item_options:
        selected_option = st.selectbox("Choose item to view details:", item_options)
        # Find the selected row index
        selected_idx = item_options.index(selected_option)
        selected_item = original_filtered.iloc[selected_idx]

        st.markdown(f"""
            <div class="detail-box">
                <h3 style="margin-top: 0 !important; color: #1b5e20 !important; font-weight: 700 !important;">🏷️ {selected_item['waste_name']}</h3>
                <p style="color: #222222 !important;"><strong>Category:</strong> {selected_item['category']} | <strong>Recyclable:</strong> {selected_item['recyclable']} | <strong>Confidence:</strong> {selected_item['confidence']}%</p>
                <hr style="border: 0.5px solid #d0e7b5 !important; margin: 1rem 0 !important;">
                <p style="color: #222222 !important;"><strong style="color: #2e7d32 !important;">🚮 Disposal Method:</strong><br>{selected_item['disposal_method']}</p>
                <p style="color: #222222 !important;"><strong style="color: #c62828 !important;">🌍 Environmental Impact:</strong><br>{selected_item['impact']}</p>
                <p style="color: #222222 !important;"><strong style="color: #1565c0 !important;">💡 Sustainability Tips:</strong><br>{selected_item['tips']}</p>
                <p style="color: #222222 !important;"><strong style="color: #558b2f !important;">⏳ Estimated Decomposition Time:</strong> {selected_item['decomposition_time']}</p>
                <p style="color: #555555 !important; font-size: 0.8rem !important; margin-bottom: 0 !important;">Record ID: {selected_item['id']} | Captured Image: {selected_item['image_name']}</p>
            </div>
        """, unsafe_allow_html=True)
