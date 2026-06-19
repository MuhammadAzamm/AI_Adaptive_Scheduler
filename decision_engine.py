def choose_algorithm(processes):
    bursts = [p["burst"] for p in processes]
    avg = sum(bursts) / len(bursts)

    if avg < 4:
        return "SJF"
    elif avg < 8:
        return "FCFS"
    else:
        return "ROUND_ROBIN"