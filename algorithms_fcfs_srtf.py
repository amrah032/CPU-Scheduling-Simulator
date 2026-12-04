import copy


def simulate_fcfs(processes):
    procs = sorted(copy.deepcopy(processes), key=lambda p: (p['arrival_time'], p['process_id']))
    done, time, timeline = 0, 0, []

    while done < len(procs):
        ready = [p for p in procs if p['arrival_time'] <= time and p['remaining_time'] > 0]
        if ready:
            curr = ready[0]
            timeline.append((time, curr['process_id']))
            curr['remaining_time'] -= 1
            if curr['remaining_time'] == 0:
                curr['completion_time'] = time + 1
                done += 1
        else:
            timeline.append((time, 'idle'))
        time += 1

    return timeline, procs


def simulate_srtf(processes):
    procs = sorted(copy.deepcopy(processes), key=lambda p: (p['arrival_time'], p['process_id']))
    done, time, timeline = 0, 0, []

    while done < len(procs):
        ready = [p for p in procs if p['arrival_time'] <= time and p['remaining_time'] > 0]
        if ready:
            curr = min(ready, key=lambda p: (p['remaining_time'], p['arrival_time'], p['process_id']))
            timeline.append((time, curr['process_id']))
            curr['remaining_time'] -= 1
            if curr['remaining_time'] == 0:
                curr['completion_time'] = time + 1
                done += 1
        else:
            timeline.append((time, 'idle'))
        time += 1

    return timeline, procs
