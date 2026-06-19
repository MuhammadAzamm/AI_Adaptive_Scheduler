def fcfs(processes):
    processes = sorted(processes, key=lambda x: x["arrival"])

    time = 0
    schedule = []

    for p in processes:
        start = time
        end = time + p["burst"]

        schedule.append((p["id"], start, end))
        time = end

    return schedule