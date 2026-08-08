import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="The Afterlife of Your Stuff — Viz Con 2026", page_icon="🗑️", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
    .main {background-color: #f0ede8;} .stApp {max-width: 100%; margin: 0; padding: 0; background-color: #f0ede8;}
    .block-container {max-width: 100% !important; padding-left: 3rem !important; padding-right: 3rem !important; padding-top: 2rem !important;}
    section[data-testid="stSidebar"] {display: none;} .main .block-container {overflow: visible !important;}
    [data-testid="stAppViewContainer"] {overflow-y: auto !important;} .stPlotlyChart > div {overflow: visible !important;}
    .big-stat {font-size: 3.2rem; font-weight: bold; color: #606c38; text-align: center; margin: 0;}
    .stat-label {font-size: 1rem; color: #666; text-align: center; margin-top: 0;}
    .section-header {font-size: 1.9rem; font-weight: 700; color: #283618; border-left: 4px solid #606c38; padding-left: 16px; margin-top: 3rem; margin-bottom: 1rem;}
    .insight-box {background: linear-gradient(135deg, #dde5b6 0%, #c2d69b 100%); border: 1px solid #606c38; border-radius: 12px; padding: 24px; margin: 16px 0;}
    .story-text {font-size: 1.2rem; color: #283618; line-height: 1.9;}
    div[data-testid="stMetric"] {background-color: #fff; border: 1px solid #dde5b6; border-radius: 12px; padding: 16px;}
    .stPlotlyChart {overflow: visible !important;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    journeys = pd.read_csv("data/waste_journeys.csv")
    stats = pd.read_csv("data/waste_global_stats.csv")
    trade = pd.read_csv("data/waste_trade_flows.csv")
    return journeys, stats, trade

journeys, stats, trade = load_data()

# HOOK
st.markdown("""
<h1 style='text-align: center; font-size: 3rem; color: #283618; margin-top: 2rem;'>🗑️ The Afterlife of Your Stuff</h1>
<p style='text-align: center; font-size: 1.3rem; color: #555; line-height: 1.6;'>
There is no "away." Every object you've ever thrown out still exists somewhere on Earth.<br>
<em>Follow it.</em></p>
""", unsafe_allow_html=True)
st.markdown("---")

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('<p class="big-stat">9%</p>', unsafe_allow_html=True)
    st.markdown('<p class="stat-label">of all plastic ever made has been recycled</p>', unsafe_allow_html=True)
with col2:
    st.markdown('<p class="big-stat">171T</p>', unsafe_allow_html=True)
    st.markdown('<p class="stat-label">pieces of plastic currently in the ocean</p>', unsafe_allow_html=True)
with col3:
    st.markdown('<p class="big-stat">500 yrs</p>', unsafe_allow_html=True)
    st.markdown('<p class="stat-label">for a plastic bag to decompose</p>', unsafe_allow_html=True)

st.markdown("""
<div class="insight-box"><p class="story-text">
<strong>You threw it "away." But away doesn't exist.</strong> That phone you recycled? 
75% chance it's in a dump in Ghana. That t-shirt you donated? It's in a desert in Chile, 
visible from space. That coffee cup? The plastic lining means it can never be composted.
<br><br>Every object has an afterlife. And it's usually in someone else's backyard.
</p></div>
""", unsafe_allow_html=True)

# JOURNEY TRACKER
st.markdown('<p class="section-header">Where Does It Actually Go? Track the Journey</p>', unsafe_allow_html=True)
st.markdown("*Select an item to follow its journey from purchase to final resting place.*")

selected_item = st.selectbox("Choose an item:", journeys['item'].tolist(), index=1)
item = journeys[journeys['item'] == selected_item].iloc[0]

col1, col2 = st.columns([1, 1])
with col1:
    st.markdown(f"### {item['icon']} {item['item']}")
    st.markdown(f"**Made in:** {item['origin_country']}")
    st.markdown(f"**Bought in:** {item['purchase_city']}")
    st.markdown(f"**You put it in:** {item['disposal_method']}")
    st.markdown(f"**It traveled:** {item['journey_km']:,.0f} km")
    st.markdown(f"**It ended up in:** {item['final_destination']}")
    st.markdown(f"**Time to decompose:** {item['time_to_decompose']}")
    st.markdown(f"**Fate:** *{item['fate']}*")
with col2:
    # Journey visualization
    stages = ['Manufactured', 'Purchased', 'Disposed', 'Transported', 'Final Destination']
    locations = [item['origin_country'], item['purchase_city'], item['disposal_method'],
                 f"{item['journey_km']:,.0f} km journey", item['final_destination']]
    fig_journey = go.Figure(go.Funnel(y=stages, x=[100, 80, 60, 40, 20],
        textinfo="text", text=locations, marker_color=['#606c38', '#a7c957', '#dda15e', '#bc6c25', '#9b2226']))
    fig_journey.update_layout(template="plotly_white", height=350, plot_bgcolor="#f0ede8",
        paper_bgcolor="#f0ede8", font=dict(color="#283618"), margin=dict(t=20, b=20))
    st.plotly_chart(fig_journey, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})

# DECOMPOSITION TIMELINE
st.markdown('<p class="section-header">How Long Will It Outlast You?</p>', unsafe_allow_html=True)

decomp_data = journeys[['item', 'icon', 'time_to_decompose']].copy()
decomp_data['years'] = [450, 1000, 200, 30, 999, 40, 500, 1000000, 2000, 500]
decomp_data = decomp_data.sort_values('years', ascending=True)

fig_decomp = go.Figure(go.Bar(
    y=[f"{row['icon']} {row['item']}" for _, row in decomp_data.iterrows()],
    x=decomp_data['years'], orientation='h', marker_color='#606c38',
    text=decomp_data['time_to_decompose'], textposition='outside', textfont=dict(size=10)
))
fig_decomp.update_layout(template="plotly_white", height=400, plot_bgcolor="#f0ede8", paper_bgcolor="#f0ede8",
    xaxis=dict(title="Years to Decompose (log scale)", type="log"), font=dict(color="#283618"), margin=dict(l=180, r=100))
st.plotly_chart(fig_decomp, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})

# WASTE TRADE
st.markdown('<p class="section-header">The Global Waste Trade: Rich Countries Export Their Trash</p>', unsafe_allow_html=True)

fig_trade = go.Figure(go.Sankey(
    node=dict(label=["United States", "EU", "Japan", "UK", "Australia", "South Korea",
                     "China (Banned)", "Turkey", "Malaysia", "Southeast Asia", "Ghana", "Chile", "Philippines", "Indonesia", "Poland"],
              color=['#457b9d']*6 + ['#e63946']*9),
    link=dict(
        source=[0, 1, 1, 0, 1, 5, 2, 3, 4, 5],
        target=[6, 7, 8, 9, 10, 12, 12, 14, 13, 12],
        value=[7, 1.5, 0.8, 2.5, 1.2, 0.05, 1.0, 0.3, 0.2, 0.05],
        color=['rgba(69,123,157,0.3)']*10
    )
))
fig_trade.update_layout(template="plotly_white", height=400, plot_bgcolor="#f0ede8",
    paper_bgcolor="#f0ede8", font=dict(color="#283618", size=11))
st.plotly_chart(fig_trade, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})

st.markdown("""
<div class="insight-box"><p class="story-text">
<strong>Until 2018, 70% of the world's recyclable plastic went to China.</strong> Then China banned it. 
Now it piles up in Malaysia, Turkey, and Southeast Asia — or just goes to landfill. 
"Recycling" for most wealthy nations was always just <em>exporting the problem</em>.
</p></div>
""", unsafe_allow_html=True)

# STATS
st.markdown('<p class="section-header">The Numbers That Should Keep You Up at Night</p>', unsafe_allow_html=True)
for _, row in stats.iterrows():
    st.markdown(f"**{row['stat']}:** {row['value']} — *{row['context']}*")

# CONCLUSION
st.markdown('<p class="section-header">There Is No "Away"</p>', unsafe_allow_html=True)
st.markdown("""
<div class="insight-box"><p class="story-text">
🗑️ <strong>9.2 billion tons</strong> of plastic have been produced since 1950. Only 9% recycled.
<br>📱 <strong>Your old phone</strong> has a 75% chance of ending up in Agbogbloshie, Ghana — the world's largest e-waste dump.
<br>👕 <strong>92 million tons</strong> of textiles are thrown away annually — a garbage truck every second.
<br>🌊 <strong>171 trillion pieces</strong> of plastic float in our oceans — 6x more than plankton.
<br>🚫 <strong>"Recycling" was mostly exporting</strong> — and that door is now closed.
<br><br><em>Every object you own will outlive you. The question isn't where you'll throw it. 
It's where it will be in 500 years — because that place already exists.</em>
</p></div>
""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("""<p style='text-align: center; color: #888; font-size: 0.85rem;'>
<strong>Viz Con 2026</strong> | Data: Basel Convention | UN Comtrade | World Bank | Ocean Conservancy | UN E-Waste Monitor</p>""", unsafe_allow_html=True)
