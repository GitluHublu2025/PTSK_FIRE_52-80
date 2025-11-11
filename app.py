import streamlit as st
from pathlib import Path
st.set_page_config(page_title="FIRE Estimator", layout="wide")
st.title("FIRE Estimator (Generated)")
st.markdown("Top-up needed at start (INR): 0")
st.markdown("Minimum portfolio observed in simulation (INR): 27,776,160")
st.markdown("Success (stays above buffer all years): True")
st.image("portfolio_chart.png", caption="Portfolio vs Buffer and Annual Expenses - PNG")
excel_path = Path("fire_estimate.xlsx")
if excel_path.exists():
    with open(excel_path,"rb") as f:
        st.download_button("Download FIRE Excel", data=f.read(), file_name="fire_estimate.xlsx")
