import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from analytics.analytics_engine import get_core_metrics
from datetime import datetime, timedelta
import random

# Color palettes to match UI
COLORS = ['#4F46E5', '#8B5CF6', '#10B981', '#F59E0B', '#EF4444', '#94A3B8']

def create_intent_pie_chart():
    metrics = get_core_metrics()
    intent_data = metrics.get("intent_distribution", {})
    if not intent_data:
        fig = go.Figure()
        fig.add_annotation(text="No data available yet", x=0.5, y=0.5, showarrow=False, font=dict(color="#94A3B8"))
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', xaxis=dict(visible=False), yaxis=dict(visible=False))
        return fig
    
    # Clean up potentially long LLM output labels
    cleaned_intent_data = {}
    for k, v in intent_data.items():
        clean_k = k.split(":")[-1].strip()
        if len(clean_k) > 20:
            clean_k = clean_k[:17] + "..."
        cleaned_intent_data[clean_k] = cleaned_intent_data.get(clean_k, 0) + v
        
    df = pd.DataFrame(list(cleaned_intent_data.items()), columns=["Intent", "Count"])
    # Sort for visual consistency
    df = df.sort_values(by="Count", ascending=False)
    
    fig = px.pie(df, values='Count', names='Intent', hole=0.6,
                 color_discrete_sequence=COLORS)
    
    # Clean up layout
    fig.update_layout(
        height=250,
        showlegend=True,
        legend=dict(orientation="h", yanchor="top", y=-0.1, xanchor="center", x=0.5, font=dict(color="#475569")),
        margin=dict(t=10, b=40, l=10, r=10),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        annotations=[dict(text=f"<b>{df['Count'].sum()}</b><br>Total", x=0.5, y=0.5, font_size=20, font_color="#0F172A", showarrow=False)]
    )
    fig.update_traces(textinfo='none')
    return fig

def create_sentiment_bar_chart():
    metrics = get_core_metrics()
    sentiment_data = metrics.get("sentiment_distribution", {})
    if not sentiment_data:
        fig = go.Figure()
        fig.add_annotation(text="No data available yet", x=0.5, y=0.5, showarrow=False, font=dict(color="#94A3B8"))
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', xaxis=dict(visible=False), yaxis=dict(visible=False))
        return fig
        
    df = pd.DataFrame(list(sentiment_data.items()), columns=["Sentiment", "Count"])
    
    fig = px.pie(df, values='Count', names='Sentiment', hole=0.6,
                 color_discrete_map={"Positive": "#10B981", "Neutral": "#F59E0B", "Negative": "#EF4444"})
    
    fig.update_layout(
        height=250,
        showlegend=True,
        legend=dict(orientation="h", yanchor="top", y=-0.1, xanchor="center", x=0.5, font=dict(color="#475569")),
        margin=dict(t=10, b=40, l=10, r=10),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        annotations=[dict(text=f"<b>{df['Count'].sum()}</b><br>Total", x=0.5, y=0.5, font_size=20, font_color="#0F172A", showarrow=False)]
    )
    fig.update_traces(textinfo='none')
    return fig

def create_conversations_line_chart():
    metrics = get_core_metrics()
    conversations = metrics.get("conversations_over_time", {})
    
    dates = []
    counts = []
    for i in range(6, -1, -1):
        date_obj = datetime.now() - timedelta(days=i)
        date_str = date_obj.strftime('%Y-%m-%d')
        dates.append(date_obj.strftime('%b %d'))
        counts.append(conversations.get(date_str, 0))
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates, y=counts,
        mode='lines+markers',
        line=dict(color='#4F46E5', width=3),
        marker=dict(size=8, color='#4F46E5', line=dict(width=2, color='white'))
    ))
    
    fig.update_layout(
        height=250,
        margin=dict(t=10, b=30, l=30, r=10),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False, zeroline=False, color="#64748B"),
        yaxis=dict(showgrid=True, gridcolor="#E2E8F0", zeroline=False, color="#64748B"),
    )
    return fig

