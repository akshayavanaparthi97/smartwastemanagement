import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai

# --- Restrict access ---
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("⛔ Access Denied. Please log in from the main page.")
    st.stop()

# --- Load and configure Gemini ---
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("❌ Missing GEMINI_API_KEY in .env.")
    st.stop()

genai.configure(api_key=api_key)

try:
    model = genai.GenerativeModel("gemini-2.0-flash")  # ✅ Use free model name
except Exception as e:
    st.error(f"❌ Failed to load Gemini model: {str(e)}")
    st.stop()

# --- UI ---
st.set_page_config(page_title="♻️ Waste Type Precaution Summarizer", layout="wide")
st.title("♻️ Waste Type Precaution Summarizer (Gemini AI)")

prompt = st.text_area("📝 Enter a prompt", "List 3 safety and disposal precautions for plastic waste")

if st.button("Generate Summary"):
    if not prompt.strip():
        st.warning("⚠️ Please enter a valid prompt.")
    else:
        try:
            with st.spinner("💬 Generating response..."):
                response = model.generate_content(prompt)
                summary = response.text
                st.success("✅ Summary:")
                st.markdown(f"```markdown\n{summary}\n```")
        except Exception as e:
            st.error(f"❌ Gemini Error: {str(e)}")
