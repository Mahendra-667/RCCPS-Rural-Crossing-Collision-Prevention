import streamlit as st
from src.models import Vehicle, CrossingUser, SensorStatus
from src.warning_controller import assess_risk

st.set_page_config(page_title="RCCPS PoC", page_icon="🚦", layout="centered")
st.title("RCCPS — Rural Crossing Collision Prevention")
st.caption("Software simulation only • Inputs are not live sensors")
speed = st.slider("Approaching vehicle speed (km/h)", 0, 120, 60)
distance = st.slider("Distance to conflict point (m)", 1, 250, 60)
present = st.toggle("Crossing user detected", value=True)
user_type = st.selectbox("Crossing-user type", ["pedestrian","cyclist","animal","motorcycle","tractor"])
occupancy = st.slider("Estimated crossing occupancy (seconds)", 0, 20, 6)
radar_ok = st.toggle("Radar input available", value=True)
crossing_ok = st.toggle("Crossing sensor available", value=True)
comm_ok = st.toggle("Roadside communication available", value=True)
gps_ok = st.toggle("Onboard GPS available", value=True)
r = assess_risk(Vehicle(float(speed),float(distance)),
    CrossingUser(user_type,float(occupancy),present),
    SensorStatus(radar_ok,crossing_ok,comm_ok,gps_ok,True))
st.subheader("Risk state: " + r.state)
st.write(r.reason)
c1,c2 = st.columns(2)
c1.metric("Time to conflict","—" if r.time_to_conflict_s is None else f"{r.time_to_conflict_s:.2f} s")
c2.metric("Estimated stopping distance","—" if r.stopping_distance_m is None else f"{r.stopping_distance_m:.1f} m")
st.info("Roadside output: " + r.roadside_warning)
st.info("Onboard output: " + r.onboard_warning)
st.warning("Demonstrator logic only. Do not use for real traffic control or driving decisions.")
