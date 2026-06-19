import streamlit as st
import matplotlib.pyplot as plt
import psutil
import time

from real_process_reader import get_real_processes
from decision_engine import choose_algorithm
from fcfs import fcfs
from sjf import sjf
from round_robin import round_robin


# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="AI CPU Scheduler", layout="wide")

st.title("🧠 AI-Based Adaptive CPU Scheduler")
st.markdown("Real OS Process Simulation + AI Decision System")

# -----------------------------
# SESSION STATE
# -----------------------------
if "processes" not in st.session_state:
    st.session_state.processes = []

# -----------------------------
# LOAD PROCESSES
# -----------------------------
st.sidebar.header("⚙ Controls")

if st.sidebar.button("📥 Load Real Processes"):
    st.session_state.processes = get_real_processes(8)
    st.success("Processes Loaded Successfully!")

# -----------------------------
# SHOW PROCESSES
# -----------------------------
st.subheader("📋 System Processes")

if st.session_state.processes:
    st.table(st.session_state.processes)
else:
    st.warning("No processes loaded yet")

# -----------------------------
# GANTT CHART
# -----------------------------
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

def draw_gantt(schedule):

    if not schedule:
        st.error("No schedule generated to display Gantt chart!")
        return

    # -----------------------------
    # FIGURE SETUP (CLEAN & MODERN)
    # -----------------------------
    fig, ax = plt.subplots(figsize=(8, 4))
    fig.patch.set_facecolor("#f5f7fa")  # light background

    # -----------------------------
    # COLORS (SOFT PROFESSIONAL PALETTE)
    # -----------------------------
    colors = plt.cm.Set3(np.linspace(0, 1, len(schedule)))

    # -----------------------------
    # BUILD CHART
    # -----------------------------
    for i, (pid, start, end) in enumerate(schedule):

        ax.barh(
            y=i,
            width=end - start,
            left=start,
            height=0.6,
            color=colors[i],
            edgecolor="black",
            alpha=0.9
        )

        # Process label inside bar
        ax.text(
            start + (end - start) / 2,
            i,
            pid,
            ha="center",
            va="center",
            fontsize=10,
            fontweight="bold",
            color="black"
        )

    # -----------------------------
    # AXIS LABELS (IMPORTANT UPGRADE)
    # -----------------------------
    ax.set_xlabel("⏱ CPU Time Units", fontsize=12, fontweight="bold")
    ax.set_ylabel("📌 Processes", fontsize=12, fontweight="bold")
    ax.set_title("🧠 CPU Scheduling Gantt Chart (OS Simulation)", fontsize=14, fontweight="bold")

    # -----------------------------
    # Y AXIS TICKS (PROCESS IDs)
    # -----------------------------
    ax.set_yticks(range(len(schedule)))
    ax.set_yticklabels([pid for pid, _, _ in schedule])

    # -----------------------------
    # X AXIS TICKS (TIME SCALE)
    # -----------------------------
    max_time = max(end for _, _, end in schedule)
    ax.set_xticks(range(0, max_time + 1))

    # -----------------------------
    # GRID (CLEAN LOOK)
    # -----------------------------
    ax.grid(axis="x", linestyle="--", alpha=0.4)

    # -----------------------------
    # STYLE IMPROVEMENTS
    # -----------------------------
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()

    # -----------------------------
    # STREAMLIT RENDER
    # -----------------------------
    st.pyplot(fig)

# -----------------------------
# RUN SCHEDULER
# -----------------------------
if st.button("🚀 Run AI Scheduler"):

    if len(st.session_state.processes) == 0:
        st.error("⚠ Please load processes first!")
    else:

        algo = choose_algorithm(st.session_state.processes)
        st.success(f"🤖 AI Selected Algorithm: {algo}")

        if algo == "FCFS":
            schedule = fcfs(st.session_state.processes)
        elif algo == "SJF":
            schedule = sjf(st.session_state.processes)
        else:
            schedule = round_robin(st.session_state.processes)

        st.subheader("📊 Gantt Chart")
        draw_gantt(schedule)

# -----------------------------
# 🔴 FIXED LIVE SYSTEM STATS
# -----------------------------
st.subheader("🔴 Live System Stats")

# 🔥 IMPORTANT FIX: interval makes CPU real
cpu = psutil.cpu_percent(interval=1)
ram = psutil.virtual_memory().percent
process_count = len(psutil.pids())

col1, col2, col3 = st.columns(3)

col1.metric("CPU Usage", f"{cpu}%")
col2.metric("RAM Usage", f"{ram}%")
col3.metric("Active Processes", process_count)