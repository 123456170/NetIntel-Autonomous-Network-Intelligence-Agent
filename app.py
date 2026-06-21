import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
import random
from faker import Faker

fake = Faker()

# Simulated Network Data
def generate_network_data():
    devices = ['Router1', 'Switch1', 'Firewall1', 'LB1', 'AP1']
    interfaces = ['Gi0/1', 'Gi0/2', 'Te1/0', 'Eth0']
    
    data = []
    for _ in range(20):
        data.append({
            'Device': random.choice(devices),
            'Interface': random.choice(interfaces),
            'Status': random.choice(['Up', 'Down']),
            'Utilization (%)': random.randint(10, 95),
            'Latency (ms)': random.randint(5, 150),
            'Packet Loss (%)': round(random.uniform(0, 5), 2),
            'Last Updated': datetime.now() - timedelta(minutes=random.randint(0, 60))
        })
    return pd.DataFrame(data)

def predict_saturation():
    utilization = random.randint(60, 95)
    if utilization > 70:
        time_to_sat = round((100 - utilization) / random.uniform(1, 5), 1)
        return f"⚠️ Warning: {utilization}% utilization. Estimated saturation in {time_to_sat} hours."
    return "✅ All links under 70% utilization."

# Streamlit App
st.set_page_config(page_title="NetIntel - Network Intelligence", layout="wide")
st.title("🛡️ NetIntel: Autonomous Network Intelligence Agent")
st.markdown("**Real-time Monitoring • Predictive Analytics • Auto-Remediation**")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Network Health Score", "94/100", "↑2")
with col2:
    st.metric("Active Devices", "47", "0")
with col3:
    st.metric("Open Alerts", "3", "↓1")

tab1, tab2, tab3, tab4 = st.tabs(["📊 Dashboard", "🔍 Monitoring", "📈 Predictive Analysis", "🚨 Incident Response"])

with tab1:
    st.subheader("Current Network Status")
    df = generate_network_data()
    st.dataframe(df, use_container_width=True)
    
    fig = px.bar(df, x='Device', y='Utilization (%)', color='Status', title="Bandwidth Utilization by Device")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Device & Interface Monitoring")
    selected_device = st.selectbox("Select Device", df['Device'].unique())
    device_df = df[df['Device'] == selected_device]
    st.dataframe(device_df)
    
    if st.button("Simulate Interface Shutdown"):
        st.success("Interface shutdown executed → Failover to redundant path initiated.")

with tab3:
    st.subheader("72-Hour Predictive Analysis")
    st.info(predict_saturation())
    
    dates = pd.date_range(datetime.now() - timedelta(hours=72), periods=12, freq='6h')
    trend = pd.DataFrame({
        'Time': dates,
        'Avg Utilization (%)': [random.randint(45, 85) for _ in range(12)]
    })
    fig_trend = px.line(trend, x='Time', y='Avg Utilization (%)', title="Traffic Trend (Last 72 Hours)")
    st.plotly_chart(fig_trend, use_container_width=True)
    
    st.subheader("Top 5 Traffic Sources")
    for _ in range(5):
        st.write(f"• {fake.ipv4()} - High volume flow detected")

with tab4:
    st.subheader("Incident Response Simulator")
    incident = st.selectbox("Select Incident", ["Link Down", "BGP Flap", "High Latency"])
    
    if st.button("Trigger Auto-Response"):
        if incident == "Link Down":
            st.success("Physical check (CDP/LLDP) complete → Failover successful → NOC alerted")
        elif incident == "BGP Flap":
            st.success("Route table captured → Dampening policy applied")
        else:
            st.success("Traceroute completed → QoS policy deployed")

st.sidebar.header("NetIntel Controls")
if st.sidebar.button("Generate Full Health Report"):
    st.sidebar.success("✅ Network Health: 94/100\nTop Issues: Minor latency on AP1\nCapacity Trend: Stable")

st.caption("NetIntel v1.0 | Autonomous Enterprise Network Agent")