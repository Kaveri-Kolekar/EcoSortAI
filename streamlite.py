import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

LOG_FILE = "detections.csv"

st.set_page_config(page_title="Smart EcoSort Dashboard", layout="wide")

st.title("♻ Smart EcoSort Waste Detection Dashboard")

# Load data
if not os.path.exists(LOG_FILE):
    st.error("No detections.csv file found.")
    st.stop()

df = pd.read_csv(LOG_FILE)

if df.empty:
    st.warning("No detection data available.")
    st.stop()

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["date"] = df["timestamp"].dt.date

# ---- Statistics ----
st.subheader("📊 System Statistics")

col1, col2 = st.columns(2)

total = len(df)
most_common = df["waste_type"].value_counts().idxmax()

col1.metric("Total Detections", total)
col2.metric("Most Detected Waste", most_common)

# ---- Waste Distribution ----
st.subheader("🗑 Waste Type Distribution")

'''fig1, ax1 = plt.subplots(figsize = (0.6, 0.6), dpi = 100)
df["waste_type"].value_counts().plot(kind="bar", ax=ax1)
ax1.set_xlabel("Waste Type")
ax1.set_ylabel("Count")
st.pyplot(fig1)'''
# Create 3 columns: left spacer, graph, right spacer
left, center, right = st.columns([2, 1, 2])

with center:
    fig, ax = plt.subplots(figsize=(2.5, 2.5), dpi=100)
    df["waste_type"].value_counts().plot(kind="bar", ax=ax)
    ax.set_title("Waste Distribution", fontsize=8)
    ax.tick_params(axis='x', labelsize=6, rotation=45)
    ax.tick_params(axis='y', labelsize=6)
    st.pyplot(fig, use_container_width=False)

# ---- Daily Trend ----
st.subheader("📈 Daily Detection Trend")

# Create 3 columns: left spacer, graph, right spacer
left, center, right = st.columns([2, 1, 2])

with center:
    daily_counts = df.groupby("date").size()

    fig2, ax2 = plt.subplots(figsize=(2.5, 2.5), dpi=100)
    daily_counts.plot(kind="line", ax=ax2)

    ax2.set_title("Daily Trend", fontsize=8)
    ax2.tick_params(axis='x', labelsize=6, rotation=45)
    ax2.tick_params(axis='y', labelsize=6)

    st.pyplot(fig2, use_container_width=False)

'''daily_counts = df.groupby("date").size()

fig2, ax2 = plt.subplots()
daily_counts.plot(kind="line", ax=ax2)
ax2.set_xlabel("Date")
ax2.set_ylabel("Number of Detections")
st.pyplot(fig2)'''



# ---- Raw Data ----
st.subheader("📄 Detection Log")
st.dataframe(df.sort_values("timestamp", ascending=False))