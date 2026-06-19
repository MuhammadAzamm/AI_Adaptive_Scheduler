from real_process_reader import get_real_processes
from fcfs import fcfs
from sjf import sjf
from round_robin import round_robin
from decision_engine import choose_algorithm
from gantt_chart import draw_gantt_chart

# 🔥 REAL LAPTOP PROCESSES
processes = get_real_processes(8)

print("\n📥 REAL SYSTEM PROCESSES:")
for p in processes:
    print(p)

algo = choose_algorithm(processes)

print(f"\n🚀 Selected Algorithm: {algo}")

if algo == "FCFS":
    schedule = fcfs(processes)
elif algo == "SJF":
    schedule = sjf(processes)
else:
    schedule = round_robin(processes)

draw_gantt_chart(schedule)