import streamlit as st

def get_user_role():

    st.sidebar.title("🎛️ NYU AV Dashboard")

    role = st.sidebar.radio(
        "Select Your Role",
        ["Technician", "Manager"]
    )

    st.sidebar.divider()

    st.sidebar.subheader("Current User")

    st.sidebar.write(f"**Role:** {role}")

    st.sidebar.write("### Permissions")

    st.sidebar.write(" View Inventory")

    st.sidebar.write("View Staff Schedule")

    if role == "Manager":
        st.sidebar.write("Trigger Device Commands")
    else:
        st.sidebar.write("Trigger Device Commands")

    return role