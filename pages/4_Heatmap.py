import streamlit as st
import folium
from streamlit_folium import folium_static
from geopy.geocoders import Nominatim

# --- Restrict access ---
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("⛔ Access Denied. Please log in from the main page.")
    st.stop()

st.set_page_config(page_title="Waste Density Map", layout="wide")

st.title("📍 Waste Density Heatmap")
st.write("This page displays high waste density areas based on selected location.")

city = st.selectbox("Select City", ["Hyderabad", "Mumbai", "Bangalore", "Chennai", "Delhi"])
area = st.text_input("Enter Area (e.g., Kukatpally, Bandra, etc.)")

if st.button("Show Waste Hotspots"):
    location_text = f"{area}, {city}"
    geolocator = Nominatim(user_agent="waste-locator")
    location = geolocator.geocode(location_text)

    if location:
        lat, lon = location.latitude, location.longitude
        st.success(f"Location found: {location.address}")

        m = folium.Map(location=[lat, lon], zoom_start=13)

        # Dummy Markers
        folium.Marker([lat + 0.005, lon + 0.005], popup="Waste Hotspot 1", icon=folium.Icon(color="red")).add_to(m)
        folium.Marker([lat - 0.004, lon - 0.006], popup="Waste Hotspot 2", icon=folium.Icon(color="orange")).add_to(m)

        st.write("🗺️ Waste density areas are marked below:")
        folium_static(m)
    else:
        st.error("⚠️ Unable to locate the entered area. Try refining the name.")
