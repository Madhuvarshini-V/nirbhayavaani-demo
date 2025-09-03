import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="NirbhayaVaani Demo", layout="centered")

st.title("🟣 Nirbhayavaani - Crime Reporting Demo")
st.write("This is a demo version where victims can report incidents in their own language. "
         "The AI checks authenticity and forwards to NGOs.")

# Input section
user_text = st.text_area("✍️ Describe the incident:", placeholder="Type here...")

# Translation
if st.button("Translate to English"):
    if user_text.strip():
        translated = GoogleTranslator(source='auto', target='en').translate(user_text)
        st.success(f"**Translated Report:** {translated}")
    else:
        st.warning("⚠️ Please enter some text first.")

# Fake/Real detection (mock demo)
if st.button("Check Authenticity (Demo)"):
    if user_text.strip():
        st.info("✅ AI Result: This report appears **GENUINE** (demo mode).")
    else:
        st.warning("⚠️ Please enter some text first.")

# NGO forward (mock demo)
if st.button("Forward to NGO (Demo)"):
    st.success("📩 Report has been forwarded to NGO (demo mode).")
