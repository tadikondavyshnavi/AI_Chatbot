import streamlit as st
from analytics.dashboard_metrics import generate_kpis
from analytics.visualizations import create_intent_pie_chart, create_sentiment_bar_chart
from analytics.reports import generate_summary_report

st.set_page_config(page_title="Analytics", page_icon="📊", layout="wide")

st.title("📊 Detailed Analytics")
st.markdown("Deep dive into customer support metrics and bot performance.")

# KPI Row
st.subheader("Overall Metrics")
kpis = generate_kpis()
cols = st.columns(len(kpis))
for i, kpi in enumerate(kpis):
    with cols[i]:
        st.metric(label=kpi["title"], value=kpi["value"])

st.divider()

# Charts Row
col1, col2 = st.columns(2)

with col1:
    st.subheader("Intent Distribution")
    fig1 = create_intent_pie_chart()
    if fig1:
        st.plotly_chart(fig1, use_container_width=True)
    else:
        st.info("Not enough data to display intent chart.")

with col2:
    st.subheader("Sentiment Analysis")
    fig2 = create_sentiment_bar_chart()
    if fig2:
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Not enough data to display sentiment chart.")

st.divider()

# Reports
st.subheader("Summary Report")
st.markdown(generate_summary_report())
