from algorithms_fcfs_srtf import simulate_fcfs, simulate_srtf
from algorithms_rr_stats import simulate_rr, calculate_statistics

GROUP_NAME = "K-zarma"
TIME_QUANTUM = 2


def parse_input(filename="processes.txt"):
    processes = []
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("process_id"):
                continue
            pid, arr, run = [int(x.strip()) for x in line.split(",")]
            processes.append({
                "process_id": pid,
                "arrival_time": arr,
                "running_time": run,
                "remaining_time": run,
                "completion_time": 0
            })
    return processes


def write_output(filename, timeline, stats):
    avg_wait, avg_turnaround, cpu_usage = stats
    with open(filename, "w") as f:
        for t, pid in timeline:
            f.write(f"time {t}: running process: {pid}\n")
        f.write("\n")
        f.write(f"Avarage waiting time : {round(avg_wait, 2)}\n")
        f.write(f"Avarage turnaround time: {round(avg_turnaround, 2)}\n")
        f.write(f"Avarage cpu usage   : {cpu_usage:.2f} %\n")


def main():
    processes = parse_input("processes.txt")

    for name, func in [
        ("FCRS", lambda p: simulate_fcfs(p)),
        ("SRTF", lambda p: simulate_srtf(p)),
        ("RR", lambda p: simulate_rr(p, TIME_QUANTUM))
    ]:
        timeline, completed_procs = func(processes)
        stats = calculate_statistics(timeline, completed_procs)
        write_output(f"{GROUP_NAME}_{name}.txt", timeline, stats)

    print("Done! Output files generated.")


if __name__ == "__main__":
    main()
