import streamlit as st
import os
import warnings

# Suppress Pydantic UserWarning from Langchain
warnings.filterwarnings("ignore", message=".*Core Pydantic V1 functionality isn't compatible.*")

from database.seed_data import seed_database
from analytics.dashboard_metrics import generate_kpis
from analytics.analytics_engine import get_core_metrics
from analytics.visualizations import create_intent_pie_chart, create_sentiment_bar_chart, create_conversations_line_chart

# Page configuration
st.set_page_config(
    page_title="Kickstack Bus Support",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS
def load_css():
    css_path = os.path.join(os.path.dirname(__file__), "assets", "css", "style.css")
    if os.path.exists(css_path):
        with open(css_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

from embeddings.embedding_model import get_embedding_model

# Seed database and preload models on startup
@st.cache_resource
def init_db():
    seed_database()
    # Preload embedding model so first message is fast
    get_embedding_model()

init_db()

# Fetch real metrics
metrics = get_core_metrics()

# --- Custom Sidebar Injection ---
# In a real app you might use base64 encoded images. Here we use emojis and text formatting.
st.sidebar.markdown("""
<div style="display: flex; align-items: center; margin-bottom: 1rem;">
    <div style="background-color: #D84E55; color: white; border-radius: 8px; padding: 6px 10px; font-size: 1.5rem; margin-right: 12px;">🚌</div>
    <div>
        <div style="font-weight: 700; font-size: 1.1rem; color: #0F172A;">Kickstack Bus</div>
        <div style="font-weight: 400; font-size: 0.8rem; color: #64748B;">Support Portal</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown(f"""
<div class="sidebar-box">
    <div class="sidebar-box-title">System Status</div>
    <div class="sidebar-box-content"><span class="status-dot"></span>All Systems Operational</div>
</div>

<div class="sidebar-box">
    <div class="sidebar-box-title">Current AI Model</div>
    <div class="sidebar-box-content" style="color: #475569;">Llama (Groq)</div>
    <div style="margin-top: 8px;"><span class="status-pill green">Online</span></div>
</div>

<div style="margin-top: 1.5rem; color: #0F172A; font-weight: 600; font-size: 0.85rem;">Knowledge Base</div>
<div style="color: #475569; font-size: 0.8rem; margin-top: 6px; margin-bottom: 2px;"><b>{metrics['total_documents']}</b> Documents</div>
<div style="color: #475569; font-size: 0.8rem;"><b>{metrics['total_chunks']}</b> Chunks Indexed</div>

<div style="margin-top: 2rem; display: flex; align-items: center; border-top: 1px solid #E2E8F0; padding-top: 1rem;">
    <div style="color: #475569; font-size: 1.2rem; margin-right: 8px;">✨</div>
    <div>
        <div style="color: #0F172A; font-weight: 600; font-size: 0.75rem;">Kickstack Support AI</div>
        <div style="color: #64748B; font-size: 0.7rem; margin-top: 2px;">© 2024 Kickstack Bus.</div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Top Header Area ---
header_col1, header_col2 = st.columns([3, 1])
with header_col1:
    st.markdown("""
        <div style="margin-bottom: 1.5rem;">
            <h1 style="font-size: 2rem; color: #0F172A; margin: 0; padding: 0;">Welcome to Kickstack Bus! 👋</h1>
            <p style="color: #64748B; margin-top: 0.25rem;">Book tickets, track your bus, and get instant support from our AI assistant.</p>
        </div>
    """, unsafe_allow_html=True)

with header_col2:
    st.image("assets/GENAI.png", use_container_width=True)

# --- KPI Cards Row ---
kpi1, kpi2, kpi3, kpi4 = st.columns(4)

# Helper function to render a KPI card with SVG sparkline
def render_kpi_card(title, value, trend, trend_val, icon, sparkline_color):
    trend_class = "positive" if "+" in trend else "negative"
    # Simple SVG sparkline
    points = "0,20 10,15 20,25 30,10 40,15 50,5 60,18 70,10 80,2 90,8 100,5" if trend_class == "positive" else "0,5 10,12 20,8 30,18 40,15 50,22 60,18 70,25 80,28 90,22 100,30"
    
    html = f"""
    <div class="kpi-card">
        <div style="display: flex; align-items: center;">
            <div style="background-color: {sparkline_color}20; color: {sparkline_color}; height: 32px; width: 32px; border-radius: 8px; display: flex; align-items: center; justify-content: center; margin-right: 12px; font-size: 1.2rem;">{icon}</div>
            <div>
                <div class="kpi-title">{title}</div>
                <div class="kpi-value">{value}</div>
            </div>
        </div>
    </div>
    """
    return html

with kpi1:
    st.markdown(render_kpi_card("Total Documents", str(metrics['total_documents']), "-", "", "📄", "#D84E55"), unsafe_allow_html=True)
with kpi2:
    st.markdown(render_kpi_card("Total Conversations", str(metrics['total_chats']), "-", "", "💬", "#8B5CF6"), unsafe_allow_html=True)
with kpi3:
    st.markdown(render_kpi_card("Total Messages", str(metrics['total_messages']), "-", "", "❓", "#0EA5E9"), unsafe_allow_html=True)
with kpi4:
    st.markdown(render_kpi_card("Avg. Response Time", f"{metrics['average_response_time']:.1f}ms", "-", "", "⏱", "#F59E0B"), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- Charts Row ---
chart_col1, chart_col2, chart_col3 = st.columns(3)

with chart_col1:
    st.markdown('<div style="display:flex; justify-content:space-between; margin-bottom: 1rem;"><span style="font-weight: 600; font-size: 0.9rem; color: #1E293B;">Intent Distribution</span><a href="#" style="color: #3B82F6; font-size: 0.75rem; text-decoration: none;">View all</a></div>', unsafe_allow_html=True)
    st.plotly_chart(create_intent_pie_chart(), config={'displayModeBar': False}, width="stretch")

with chart_col2:
    st.markdown('<div style="display:flex; justify-content:space-between; margin-bottom: 1rem;"><span style="font-weight: 600; font-size: 0.9rem; color: #1E293B;">Sentiment Distribution</span><a href="#" style="color: #3B82F6; font-size: 0.75rem; text-decoration: none;">View all</a></div>', unsafe_allow_html=True)
    st.plotly_chart(create_sentiment_bar_chart(), config={'displayModeBar': False}, width="stretch")

with chart_col3:
    st.markdown('<div style="display:flex; justify-content:space-between; margin-bottom: 1rem;"><span style="font-weight: 600; font-size: 0.9rem; color: #1E293B;">Conversations Over Time</span><a href="#" style="color: #3B82F6; font-size: 0.75rem; text-decoration: none;">View all</a></div>', unsafe_allow_html=True)
    st.plotly_chart(create_conversations_line_chart(), config={'displayModeBar': False}, width="stretch")

st.markdown("<br>", unsafe_allow_html=True)

# --- Bottom Section ---
bot_col1, bot_col2 = st.columns([6, 4])

with bot_col1:
    st.markdown('<div style="display:flex; justify-content:space-between; margin-bottom: 1rem;"><span style="font-weight: 600; font-size: 0.9rem; color: #1E293B;">Recent Activity</span><a href="#" style="color: #3B82F6; font-size: 0.75rem; text-decoration: none;">View all</a></div>', unsafe_allow_html=True)
    
    # Custom HTML table for pills
    activities = metrics.get('recent_activity', [])
    table_html = "<table style='width: 100%; border-collapse: collapse; font-size: 0.8rem; color: #334155;'><tr style='border-bottom: 1px solid #E2E8F0; color: #64748B; font-weight: 500;'><th style='padding: 8px 4px; text-align: left;'>Time</th><th style='padding: 8px 4px; text-align: left;'>User Question</th><th style='padding: 8px 4px; text-align: left;'>Intent</th><th style='padding: 8px 4px; text-align: left;'>Sentiment</th><th style='padding: 8px 4px; text-align: left;'>Status</th></tr>"
    
    for row in activities:
        intent_class = "blue" if "Order" in row['Intent'] or "Refund" in row['Intent'] else "yellow" if "Pricing" in row['Intent'] else "red" if "Technical" in row['Intent'] else "green"
        sentiment_class = "green" if row['Sentiment'] == "Positive" else "red" if row['Sentiment'] == "Negative" else "yellow"
        
        table_html += f"<tr style='border-bottom: 1px solid #F1F5F9;'><td style='padding: 12px 4px;'>{row['Time']}</td><td style='padding: 12px 4px;'>{row['User Question']}</td><td style='padding: 12px 4px;'><span class='status-pill {intent_class}'>{row['Intent']}</span></td><td style='padding: 12px 4px;'><span class='status-pill {sentiment_class}'>{row['Sentiment']} ☺</span></td><td style='padding: 12px 4px; color: #10B981;'>✔ {row['Status']}</td></tr>"
    table_html += "</table>"
    st.markdown(table_html, unsafe_allow_html=True)

with bot_col2:
    st.markdown('<div style="font-weight: 600; font-size: 0.9rem; color: #1E293B; margin-bottom: 1rem;">Quick Actions</div>', unsafe_allow_html=True)
    
    # We use st.components or columns with buttons mapped to pages. To keep it fully integrated with Streamlit routing, we use st.button but styled via CSS.
    qa_col1, qa_col2 = st.columns(2)
    
    with qa_col1:
        st.markdown("""
        <div class="action-card">
            <div class="action-icon-bg"><span style="font-size:1.5rem; color:#D84E55;">📊</span></div>
            <div>
                <div style="font-weight: 600; font-size: 0.8rem; color: #1E293B;">Full Analytics</div>
                <div style="font-size: 0.7rem; color: #64748B;">View Reports</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Go to Knowledge Base", key="kb_btn", width="stretch"):
            st.switch_page("pages/2_Knowledge_Base.py")
            
        st.markdown("""
        <div class="action-card" style="margin-top: 1rem;">
            <div class="action-icon-bg"><span style="font-size:1.5rem; color:#4F46E5;">📊</span></div>
            <div>
                <div style="font-weight: 600; font-size: 0.8rem; color: #1E293B;">View Analytics</div>
                <div style="font-size: 0.7rem; color: #64748B;">Explore insights</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Go to Analytics", key="analytics_btn", width="stretch"):
            st.switch_page("pages/4_Analytics.py")

    with qa_col2:
        st.markdown("""
        <div class="action-card">
            <div class="action-icon-bg"><span style="font-size:1.5rem; color:#D84E55;">💬</span></div>
            <div>
                <div style="font-weight: 600; font-size: 0.8rem; color: #1E293B;">Support Chat</div>
                <div style="font-size: 0.7rem; color: #64748B;">Talk with AI</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Go to Chat", key="chat_btn", width="stretch"):
            st.switch_page("pages/1_AI_Chatbot.py")
            
        st.markdown("""
        <div class="action-card" style="margin-top: 1rem;">
            <div class="action-icon-bg"><span style="font-size:1.5rem; color:#D84E55;">⚙</span></div>
            <div>
                <div style="font-weight: 600; font-size: 0.8rem; color: #1E293B;">System Settings</div>
                <div style="font-size: 0.7rem; color: #64748B;">Configure AI</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Go to Settings", key="settings_btn", width="stretch"):
            st.switch_page("pages/5_Settings.py")

# Footer
st.markdown("<br><hr style='border: none; border-top: 1px solid #E2E8F0;'>", unsafe_allow_html=True)
st.markdown("""
<div style="display:flex; justify-content:space-between; color:#64748B; font-size:0.75rem;">
    <div>Built with ❤ using Streamlit, LangChain, Groq & FAISS</div>
    <div>Kickstack Admin Portal v1.0.0</div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown('<div style="font-weight: 600; font-size: 1.1rem; color: #1E293B; margin-bottom: 1rem;">Project Architecture</div>', unsafe_allow_html=True)
st.image("assets/GENAI2.png", use_container_width=True)
