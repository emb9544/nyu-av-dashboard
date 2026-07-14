import streamlit as st
import pandas as pd

from auth import get_user_role
from json_control import generate_payload

st.set_page_config(
    page_title="NYU AV Dashboard",
    page_icon="🎛️",
    layout="wide"
)

role = get_user_role()

hide_streamlit_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
"""

st.markdown(hide_streamlit_style, unsafe_allow_html=True)

st.title("🎛️ NYU AV Operations Dashboard")

inventory = pd.read_csv("inventory.csv")
schedule = pd.read_csv("schedule.csv")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("AV Equipment Inventory")
    st.dataframe(inventory, use_container_width=True)

with col2:
    st.subheader("Staff Shift Schedule")
    st.dataframe(schedule, use_container_width=True)

st.divider()

st.header("🎛️ Device Controls")

if role == "Technician":

    st.warning("Technicians can view data but cannot trigger device commands.")

else:

    device = st.selectbox(
        "Select Device",
        inventory["DeviceID"]
    )

    room = inventory.loc[
        inventory["DeviceID"] == device,
        "Room"
    ].iloc[0]

    if st.button("Trigger Device Command"):

        payload = generate_payload(
            device,
            room,
            role
        )

        st.success("Device command generated successfully!")

        st.code(payload, language="json")