import streamlit as st
from src.prediction.predict import predict

st.title("🌳 Agroforestry Compatibility Dashboard")

with st.form("input_form"):
    tree = st.text_input("Tree Species")
    crop = st.text_input("Crop Species")
    region = st.text_input("Region")
    soil = st.text_input("Soil Type")
    climate = st.text_input("Climate Type")
    submit = st.form_submit_button("Check Compatibility")

if submit:
    compatibility, score, yield_outcome = predict(tree, crop, region, soil, climate)
    st.subheader("🔍 Results")
    st.write(f"**Binary Compatibility**: {'✅ Yes' if compatibility else '❌ No'}")
    st.write(f"**Compatibility Score**: {score:.2f}%")
    st.write(f"**Expected Yield Outcome**: {yield_outcome:.2f}% improvement")
    st.info("📌 Novel pair suggestions and ecological insights coming soon.")
