import matplotlib.pyplot as plt

def show_comparison(fcfs_data, sjf_data, rr_data):
    algorithms = ["FCFS", "SJF", "Round Robin"]

    waiting_times = [
        fcfs_data["wt"],
        sjf_data["wt"],
        rr_data["wt"]
    ]

    turnaround_times = [
        fcfs_data["tat"],
        sjf_data["tat"],
        rr_data["tat"]
    ]

    plt.figure()

    plt.bar(algorithms, waiting_times)
    plt.title("Average Waiting Time Comparison")
    plt.show()

    plt.figure()

    plt.bar(algorithms, turnaround_times)
    plt.title("Average Turnaround Time Comparison")
    plt.show()