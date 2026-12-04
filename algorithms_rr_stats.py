import copy
from collections import deque


def simulate_rr(processes, quantum=2):
    procs = sorted(copy.deepcopy(processes), key=lambda p: (p['arrival_time'], p['process_id']))
    done, time, timeline = 0, 0, []
    queue = deque()
    visited = set()
    curr, slice_count = None, 0

    while done < len(procs):
        for p in procs:
            if p['arrival_time'] <= time and p['process_id'] not in visited:
                queue.append(p)
                visited.add(p['process_id'])

        if curr is not None and slice_count == quantum:
            queue.append(curr)
            curr, slice_count = None, 0

        if curr is None and queue:
            curr = queue.popleft()
            slice_count = 0

        if curr is not None:
            timeline.append((time, curr['process_id']))
            curr['remaining_time'] -= 1
            slice_count += 1
            if curr['remaining_time'] == 0:
                curr['completion_time'] = time + 1
                done += 1
                curr, slice_count = None, 0
        else:
            timeline.append((time, 'idle'))

        time += 1

    return timeline, procs


def calculate_statistics(timeline, procs):
    n = len(procs)
    total_turnaround = sum(p['completion_time'] - p['arrival_time'] for p in procs)
    total_waiting = sum((p['completion_time'] - p['arrival_time']) - p['running_time'] for p in procs)

    avg_wait = total_waiting / n if n else 0.0
    avg_turnaround = total_turnaround / n if n else 0.0
    busy = sum(1 for _, pid in timeline if pid != 'idle')
    cpu_usage = (busy / len(timeline) * 100) if timeline else 0.0

    return avg_wait, avg_turnaround, cpu_usage
