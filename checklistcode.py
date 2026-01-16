import streamlit as st
import pandas as pd
import os

# ===============================
# LOGIN CREDENTIALS
# ===============================
USERNAME = "admin"
PASSWORD = "admin123"

# ===============================
# LOGIN FUNCTION
# ===============================
def login():
    st.title("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == USERNAME and password == PASSWORD:
            st.session_state.logged_in = True
            st.success("Login successful")
            st.rerun()
        else:
            st.error("Invalid username or password")

# ===============================
# SESSION STATE CHECK
# ===============================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    login()
    st.stop()

# ===============================
# APP STARTS HERE (PROTECTED)
# ===============================
st.set_page_config(page_title="Rental Checklist", layout="wide")
st.title("🏠 Rental Checklist")

# Logout button
if st.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

# ===============================
# LOAD EXCEL FILE
# ===============================
FILE_PATH = os.path.join(os.path.dirname(__file__), "rentalchecklist.xlsx")

if not os.path.exists(FILE_PATH):
    st.error("rentalchecklist.xlsx not found in app folder")
    st.stop()

df = pd.read_excel(FILE_PATH)

# ===============================
# ENSURE COMPLETED COLUMN
# ===============================
if "Completed (Yes/No)" not in df.columns:
    df["Completed (Yes/No)"] = "No"

df["Completed (Yes/No)"] = df["Completed (Yes/No)"].fillna("No")
df["Completed (Yes/No)"] = df["Completed (Yes/No)"].replace(
    {"yes": "Yes", "no": "No"}
)

# ===============================
# EDITABLE TABLE
# ===============================
edited_df = st.data_editor(
    df,
    column_config={
        "Completed (Yes/No)": st.column_config.SelectboxColumn(
            "Completed (Yes/No)",
            options=["Yes", "No"],
            required=True,
        )
    },
    hide_index=True,
    use_container_width=True,
)

# ===============================
# PROGRESS CALCULATION
# ===============================
total_items = len(edited_df)
completed_items = (edited_df["Completed (Yes/No)"] == "Yes").sum()

progress_percent = (
    round((completed_items / total_items) * 100, 2)
    if total_items > 0
    else 0
)

st.markdown("### 📊 Progress")
st.progress(progress_percent / 100)
st.metric(
    label="Completion Percentage",
    value=f"{progress_percent}%",
    delta=f"{completed_items} of {total_items} items completed"
)
