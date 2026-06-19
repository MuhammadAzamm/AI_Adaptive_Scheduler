import psutil

def get_real_processes(limit=8):
    processes = []

    for proc in psutil.process_iter(['name', 'cpu_percent']):
        try:
            info = proc.info

            burst = info['cpu_percent']
            if not burst:
                burst = 1

            processes.append({
                "id": str(info['name'])[:10],
                "arrival": 0,
                "burst": int(burst) + 1
            })

        except:
            continue

        if len(processes) >= limit:
            break

    return processes