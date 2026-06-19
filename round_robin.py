def round_robin(processes, quantum=2):
    queue = [p.copy() for p in processes]
    time = 0
    schedule = []

    remaining = {p["id"]: p["burst"] for p in processes}

    while queue:
        p = queue.pop(0)

        if remaining[p["id"]] > 0:
            start = time
            run_time = min(quantum, remaining[p["id"]])
            time += run_time
            end = time

            schedule.append((p["id"], start, end))

            remaining[p["id"]] -= run_time

            if remaining[p["id"]] > 0:
                queue.append(p)

    return schedule