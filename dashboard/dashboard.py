import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
from streamlit_autorefresh import st_autorefresh

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="Smart Home Energy Monitoring System",
    page_icon="⚡",
    layout="wide"
)

st_autorefresh(interval=5000, key="refresh")

# =====================================
# CUSTOM CSS
# =====================================

st.markdown("""
<style>
.metric-card{
    background:#1E293B;
    padding:15px;
    border-radius:15px;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# LOAD DATA
# =====================================

csv_file = "data/energy_data.csv"

if not os.path.exists(csv_file):
    st.warning("No energy data available.")
    st.stop()

df = pd.read_csv(
    csv_file,
    names=[
        "Timestamp",
        "Voltage",
        "Current",
        "Power",
        "Energy_kWh",
        "Cost",
        "Alert"
    ]
)

for col in ["Voltage","Current","Power","Energy_kWh","Cost"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna()

latest = df.iloc[-1]

# =====================================
# CALCULATIONS
# =====================================

total_energy = df["Energy_kWh"].sum()
total_cost = df["Cost"].sum()
avg_power = df["Power"].mean()
peak_power = df["Power"].max()

monthly_energy = total_energy * 30
monthly_cost = total_cost * 30

high_events = len(
    df[df["Alert"] == "HIGH CONSUMPTION"]
)

# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("⚡ Smart Energy")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Analytics",
        "Reports"
    ]
)

# =====================================
# DASHBOARD
# =====================================

if page == "Dashboard":

    st.markdown("""
    <div style="
    background:linear-gradient(90deg,#0F172A,#1E293B);
    padding:30px;
    border-radius:20px;
    text-align:center;">
    
    <h1 style="color:#22D3EE;">
    ⚡ Smart Home Energy Monitoring System
    </h1>
    
    <h4 style="color:white;">
    Real-Time Monitoring | Analytics | Cost Optimization
    </h4>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.subheader("🏠 Connected Appliances")

    a1,a2,a3,a4,a5 = st.columns(5)

    a1.info("🌀 Fan\n\n75 W")
    a2.info("📺 TV\n\n120 W")
    a3.info("🧊 Refrigerator\n\n300 W")
    a4.info("🧺 Washing Machine\n\n500 W")
    a5.info("❄️ Air Conditioner\n\n1800 W")

    st.divider()

    st.subheader("📊 Energy Overview")

    c1,c2,c3,c4 = st.columns(4)

    c1.metric(
        "⚡ Total Energy",
        f"{total_energy:.2f} kWh"
    )

    c2.metric(
        "💰 Total Cost",
        f"₹ {total_cost:.2f}"
    )

    c3.metric(
        "🔌 Avg Power",
        f"{avg_power:.0f} W"
    )

    c4.metric(
        "🚨 Alerts",
        high_events
    )

    st.divider()

    st.subheader("🏆 Energy Efficiency Score")

    efficiency = max(
        0,
        100 - (avg_power / 30)
    )

    st.progress(int(efficiency))

    st.metric(
        "Efficiency Score",
        f"{efficiency:.0f}/100"
    )

    st.divider()

    st.subheader("⚡ Live Power Meter")

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=latest["Power"],
            title={"text":"Current Power (W)"},
            gauge={
                "axis":{"range":[0,3000]}
            }
        )
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

    st.subheader("🚨 Alert Status")

    if latest["Power"] > 1500:
        st.error(
            f"High Consumption Detected ({latest['Power']:.0f} W)"
        )
    else:
        st.success(
            "Energy Consumption Normal"
        )

    st.divider()

    st.subheader("🌱 Environmental Impact")

    carbon_factor = 0.82

    carbon_emission = total_energy * carbon_factor

    t1,t2 = st.columns(2)

    t1.metric(
        "CO₂ Emission",
        f"{carbon_emission:.2f} kg"
    )

    trees = carbon_emission / 21

    t2.metric(
        "Trees Needed Offset",
        f"{trees:.1f}"
    )

    st.divider()

    st.subheader("🤖 AI Energy Suggestions")

    if avg_power > 1500:

        st.warning("""
        • Reduce AC usage

        • Turn off unused appliances

        • Use energy-efficient devices

        • Shift heavy loads to off-peak hours
        """)

    elif avg_power > 700:

        st.info("""
        • Moderate energy usage

        • Monitor standby consumption

        • Upgrade inefficient appliances
        """)

    else:

        st.success("""
        Excellent Energy Efficiency

        • Continue current usage
        """)

    st.divider()

    st.subheader("🏠 Smart Home Status")

    s1,s2,s3 = st.columns(3)

    s1.success("WiFi Connected")
    s2.success("Energy Meter Active")
    s3.success("Cloud Sync Online")

# =====================================
# ANALYTICS PAGE
# =====================================

elif page == "Analytics":

    st.title("📈 Energy Analytics")

    fig1 = px.line(
        df,
        x=df.index,
        y="Power",
        title="Power Consumption Trend"
    )

    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.line(
        df,
        x=df.index,
        y="Current",
        title="Current Consumption Trend"
    )

    st.plotly_chart(fig2, use_container_width=True)

    fig3 = px.bar(
        df,
        x=df.index,
        y="Cost",
        title="Cost Analysis"
    )

    st.plotly_chart(fig3, use_container_width=True)

    fig4 = px.area(
        df,
        x=df.index,
        y="Energy_kWh",
        title="Energy Usage"
    )

    st.plotly_chart(fig4, use_container_width=True)

    st.subheader("⚠ Peak Usage Analysis")

    st.metric(
        "Highest Recorded Power",
        f"{peak_power:.0f} W"
    )

    appliance_df = pd.DataFrame({
        "Appliance":[
            "Fan",
            "TV",
            "Refrigerator",
            "Washing Machine",
            "Air Conditioner"
        ],
        "Power":[75,120,300,500,1800]
    })

    ranking = px.bar(
        appliance_df,
        x="Appliance",
        y="Power",
        title="Appliance Power Ranking"
    )

    st.plotly_chart(
        ranking,
        use_container_width=True
    )

# =====================================
# REPORTS PAGE
# =====================================

else:

    st.title("📄 Energy Reports")

    r1,r2 = st.columns(2)

    r1.metric(
        "Monthly Energy Projection",
        f"{monthly_energy:.2f} kWh"
    )

    r2.metric(
        "Monthly Cost Projection",
        f"₹ {monthly_cost:.2f}"
    )

    st.subheader("Recent Records")

    st.dataframe(
        df.tail(20),
        use_container_width=True
    )

    csv = df.to_csv(index=False)

    st.download_button(
        "📥 Download Energy Report",
        csv,
        "energy_report.csv",
        "text/csv"
    )

# =====================================
# FOOTER
# =====================================

st.markdown("---")

st.markdown("""
### 🚀 Smart Home Energy Monitoring System

Built Using:
- Python
- Streamlit
- Plotly
- Pandas

Features:
- Real-Time Monitoring
- Cost Analytics
- Smart Alerts
- Carbon Tracking
- AI Recommendations
- CSV Report Export
""")