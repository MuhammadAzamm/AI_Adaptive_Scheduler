# AI Adaptive Scheduler

An AI-based adaptive CPU scheduling project built in Python.

## Overview

This repository simulates CPU scheduling for real system processes and chooses the best algorithm using a simple decision engine.

Features:
- Adaptive scheduler selection between FCFS, SJF, and Round Robin
- Real process sampling from the current system using `psutil`
- Gantt chart visualization with `matplotlib`
- Streamlit front-end for interactive execution and live system metrics

## Files

- `app.py`: Streamlit app for loading processes and running the AI scheduler
- `main.py`: CLI-style runner using the decision engine and Gantt chart output
- `decision_engine.py`: Algorithm selection logic based on burst time averages
- `fcfs.py`, `sjf.py`, `round_robin.py`: CPU scheduling implementations
- `gantt_chart.py`: Gantt chart rendering helper
- `real_process_reader.py`: Reads real OS processes via `psutil`
- `performance_charts.py`: Performance analysis / charting utility

## Installation

1. Create a Python virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the Streamlit app:
```bash
streamlit run app.py
```

Or run the main scheduler directly:
```bash
python main.py
```

## Notes

- The project relies on `psutil` to inspect live processes, so it must be run on a system with Python and access to process metrics.
- The decision engine chooses the scheduling algorithm adaptively based on average burst time.

