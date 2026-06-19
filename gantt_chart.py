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