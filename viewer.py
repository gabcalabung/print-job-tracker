import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Job Status Viewer")

CSV_PATH = "jobs.csv"

st.title("📄 Print Job Status")

# --------------------------
# 1. Ensure jobs.csv exists
# --------------------------
if not os.path.exists(CSV_PATH):
    st.error("jobs.csv not found. Please create the file first.")
    st.stop()

# --------------------------
# 2. Load CSV safely
# --------------------------
try:
    df = pd.read_csv(CSV_PATH, dtype=str)
except Exception as e:
    st.error(f"Error reading jobs.csv: {e}")
    st.stop()

# Check if empty
if df.empty:
    st.warning("jobs.csv has no job entries yet.")
    st.stop()

# --------------------------
# 3. Get Job ID from user input
# --------------------------
st.subheader("🔍 Enter Your Job ID")
job_id = st.text_input("Job ID:")

if job_id == "":
    st.info("Please enter your Job ID above.")
    st.stop()

job_id = job_id.strip()

# --------------------------
# 4. Find the job in CSV
# --------------------------
df["Job ID"] = df["Job ID"].astype(str).str.strip()

job_row = df[df["Job ID"] == job_id]

if job_row.empty:
    st.error(f"No job found with ID '{job_id}'.")
    st.stop()

row = job_row.iloc[0]

# --------------------------
# 5. Display job information
# --------------------------
st.success("Job Found! ✔️")

st.write("### Client Name:", row.get("Client Name", "—"))
st.write("### File Submitted:", row.get("File Name", "—"))
st.write("### Current Status:", row.get("Status", "—"))