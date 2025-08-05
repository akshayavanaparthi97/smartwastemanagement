import streamlit as st

# --- Restrict access ---
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("⛔ Access Denied. Please log in from the main page.")
    st.stop()

# --- Page content ---
st.title("Smart Waste Management System")
st.write("Monitor, detect, and understand waste types using AI-powered classification.")

