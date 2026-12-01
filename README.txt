CPU SCHEDULING SIMULATOR - DESIGN NOTES & README

1. HOW TO RUN
- Ensure Python 3.x is installed.
- Keep 'processes.txt' in the same directory as the .py files.
- Run: python main.py
- Output files (K-zarma_FCRS.txt, K-zarma_SRTF.txt, K-zarma_RR.txt) will be created in the same folder.

2. DESIGN
- Time Quantum (Round Robin): Set to 2 time units (TIME_QUANTUM = 2 in main.py).
- Tie-Breaking Policy:
  * FCFS: Sorted by arrival_time, then process_id.
  * SRTF: Sorted by remaining_time, then arrival_time, then process_id.
  * Round Robin: Newly arrived processes enter the queue before a process whose quantum just expired at the same time step.
- Idle CPU: If no process is ready, 'idle' is logged and excluded from CPU usage percentage.
- Metric Calculation: Matches the assignment sample output convention where completion time is the final active time step index of the process.
