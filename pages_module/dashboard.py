import streamlit as st
import plotly.express as px
import pandas as pd
from database import get_dashboard_stats

def show_dashboard():
    st.markdown("""
        <style>
            .dashboard-header {
                color: #1b5e20 !important;
                margin-bottom: 1.5rem;
                font-weight: 600;
            }
            .metric-card {
                background: #ffffff !important;
                border: 1px solid #e0e0e0 !important;
                border-radius: 12px;
                padding: 1.5rem;
                text-align: center;
                box-shadow: 0 4px 6px rgba(0,0,0,0.02);
            }
            .metric-val {
                font-size: 2.2rem;
                font-weight: bold;
                color: #2e7d32 !important;
            }
            .metric-label {
                font-size: 0.9rem;
                color: #444444 !important;
                text-transform: uppercase;
                margin-top: 0.25rem;
            }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("<h2 class='dashboard-header'>📊 Sustainability Analytics Dashboard</h2>", unsafe_allow_html=True)
    
    stats = get_dashboard_stats()
    
    if stats["total_uploads"] == 0:
        st.info("No stats available. Head over to the 'Analyze Waste' tab and analyze your first item to build the dashboard!")
        return

    # Metric Row
    mcol1, mcol2, mcol3 = st.columns(3)
    
    # Calculate recycle rate
    recyclable_counts = {r["recyclable"].lower(): r["count"] for r in stats["recyclables"]}
    yes_count = recyclable_counts.get("yes", 0)
    no_count = recyclable_counts.get("no", 0)
    total_recyclable_checked = yes_count + no_count
    recycle_rate = (yes_count / total_recyclable_checked * 100) if total_recyclable_checked > 0 else 0
    
    # Count unique categories
    unique_categories = len(stats["categories"])

    with mcol1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-val">{stats['total_uploads']}</div>
                <div class="metric-label">♻️ Total Items Logged</div>
            </div>
        """, unsafe_allow_html=True)
        
    with mcol2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-val">{recycle_rate:.1f}%</div>
                <div class="metric-label">📈 Recyclability Rate</div>
            </div>
        """, unsafe_allow_html=True)

    with mcol3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-val">{unique_categories}</div>
                <div class="metric-label">🗂️ Distinct Categories</div>
            </div>
        """, unsafe_allow_html=True)

    st.write("---")

    # Chart Row
    ccol1, ccol2 = st.columns(2)
    
    # Color palette
    green_colors = ['#1b5e20', '#2e7d32', '#4e9f3d', '#81c784', '#a5d6a7', '#c8e6c9', '#e8f5e9']

    with ccol1:
        st.subheader("Waste Categories")
        cat_df = pd.DataFrame(stats["categories"])
        if not cat_df.empty:
            fig_cat = px.pie(
                cat_df, 
                values='count', 
                names='category',
                color_discrete_sequence=green_colors,
                hole=0.4
            )
            fig_cat.update_layout(margin=dict(t=10, b=10, l=10, r=10))
            st.plotly_chart(fig_cat, use_container_width=True)
        else:
            st.write("No category data available.")

    with ccol2:
        st.subheader("Recyclable vs Non-Recyclable")
        rec_df = pd.DataFrame(stats["recyclables"])
        if not rec_df.empty:
            # Clean categories to capitalize
            rec_df['recyclable'] = rec_df['recyclable'].apply(lambda x: 'Recyclable' if x.strip().lower() in ['yes', 'true'] else 'Non-Recyclable')
            fig_rec = px.bar(
                rec_df,
                x='recyclable',
                y='count',
                color='recyclable',
                color_discrete_map={'Recyclable': '#4e9f3d', 'Non-Recyclable': '#d32f2f'},
                labels={'recyclable': 'Classification', 'count': 'Number of Items'}
            )
            fig_rec.update_layout(margin=dict(t=10, b=10, l=10, r=10), showlegend=False)
            st.plotly_chart(fig_rec, use_container_width=True)
        else:
            st.write("No recyclability data available.")

    # Recent Uploads
    st.write("---")
    st.subheader("⏱️ Recent Activity")
    recent_df = pd.DataFrame(stats["recent"])
    if not recent_df.empty:
        # Rename for clean output
        recent_df.columns = ["Time Logged", "Waste Item", "Category", "Recyclable", "Confidence"]
        st.dataframe(recent_df, use_container_width=True, hide_index=True)
    else:
        st.write("No recent uploads.")
