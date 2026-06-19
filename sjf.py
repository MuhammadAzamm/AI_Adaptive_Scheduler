def sjf(processes):
    processes = sorted(processes, key=lambda x: x["burst"])

    time = 0
    schedule = []

    for p in processes:
        start = time
        end = time + p["burst"]

        schedule.append((p["id"], start, end))
        time = end

    return schedule