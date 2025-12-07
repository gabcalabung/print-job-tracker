import streamlit as st
import pandas as pd
import os
import qrcode

st.set_page_config(page_title="Admin – Print Job Tracker", layout="wide")

PASSWORD = "admin123"

st.title("🖨️ Admin Panel – Print Job Manager")

password = st.text_input("Enter admin password:", type="password")
if password != PASSWORD:
    st.warning("Enter password to access the admin panel.")
    st.stop()

st.success("Logged in successfully!")


# ----------------------------------------
# Load or Initialize CSV
# ----------------------------------------
if os.path.exists("jobs.csv"):
    df = pd.read_csv("jobs.csv")
else:
    df = pd.DataFrame(columns=["Job ID", "Client Name", "File Name", "Status"])
    df.to_csv("jobs.csv", index=False)

status_options = [
    "Pending",
    "Checking Document",
    "Printing",
    "Ready for Pick Up",
    "Completed"
]

# Make sure QR code folder exists
if not os.path.exists("qrcodes"):
    os.makedirs("qrcodes")


# ----------------------------------------
# Add New Job
# ----------------------------------------
st.subheader("➕ Add New Job")

job_id = st.text_input("Job ID")
client_name = st.text_input("Client Name")
file_name = st.text_input("File Name (uploaded document)")


if st.button("Add Job"):
    if job_id and client_name and file_name:
        if job_id in df["Job ID"].astype(str).values:
            st.error("Job ID already exists!")
        else:
            df.loc[len(df)] = [job_id, client_name, file_name, "Pending"]
            df.to_csv("jobs.csv", index=False)

            # Generate QR Code
            job_url = f"https://yourapp.streamlit.app/viewer?job={job_id}"
            qr_img = qrcode.make(job_url)
            qr_path = f"qrcodes/{job_id}.png"
            qr_img.save(qr_path)

            st.success("Job added and QR code generated!")
            st.image(qr_path, caption=f"QR for Job {job_id}")
            st.write("URL:", job_url)
    else:
        st.error("Please fill in all fields.")


# ----------------------------------------
# Update Status
# ----------------------------------------
st.subheader("🔄 Update Job Status")

if not df.empty:
    selected_job = st.selectbox("Select job:", df["Job ID"])
    current_status = df[df["Job ID"] == selected_job]["Status"].values[0]

    st.write(f"*Current Status:* {current_status}")

    new_status = st.selectbox("New Status:", status_options,
                              index=status_options.index(current_status))

    if st.button("Save Status Update"):
        df.loc[df["Job ID"] == selected_job, "Status"] = new_status
        df.to_csv("jobs.csv", index=False)
        st.success("Status updated!")


# ----------------------------------------
# View All Jobs + QR Codes
# ----------------------------------------
st.subheader("📋 All Jobs")

st.dataframe(df, use_container_width=True)

st.subheader("📱 QR Codes for Each Job")

for index, row in df.iterrows():
    job_id = row["Job ID"]
    qr_path = f"qrcodes/{job_id}.png"

    job_url = f"https://yourapp.streamlit.app/viewer?job={job_id}"
    st.write(f"🔗 {job_id}: {job_url}")

    if os.path.exists(qr_path):
        st.image(qr_path, width=150)
    else:
        # regenerate if missing
        qr_img = qrcode.make(job_url)
        qr_img.save(qr_path)
        st.image(qr_path, width=150)