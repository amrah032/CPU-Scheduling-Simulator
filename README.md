# ⚙️ CPU Scheduling Simulator

An interactive, clean **CPU Scheduling Simulator** web application built to visualize **FCFS**, **SRTF**, and **Round Robin** scheduling algorithms tick by tick.

🚀 **Live Demo:** [kazarmos.vercel.app](https://kazarmos.vercel.app/)

---

## ✨ Features

- 🧠 **Core Scheduling Algorithms**
  - **FCFS** (*First-Come, First-Served*) — Non-preemptive execution ordered by arrival time
  - **SRTF** (*Shortest Remaining Time First*) — Preemptive scheduling prioritizing the shortest remaining burst time
  - **Round Robin (RR)** — Time-sliced scheduling with a configurable **Time Quantum**
- 📊 **Live Execution Timeline (Gantt Chart)**
  - Visualizes CPU execution block by block on every tick, clearly highlighting active processes and `IDLE` slots
- 📋 **Dynamic Process & Ready Queue Management**
  - Add, edit, or remove processes with custom **Arrival Time** and **Burst Time**
  - Inspect the live **Ready Queue** at any exact tick
- ⏯️ **Step-by-Step Playback Controls**
  - **Play / Pause**, step forward (`+1` tick), step backward (`-1` tick), reset, and adjust simulation speed
- 📈 **Real-Time Performance Metrics**
  - Automatic calculation of **Average Waiting Time**, **Average Turnaround Time**, and **CPU Usage (%)**

---

## 🛠️ Tech Stack

- ⚛️ **React / Next.js**
- 🎨 **Tailwind CSS**
- ▲ **Vercel** (Deployment)

---

## 🔗 Quick Link

👉 Try it live here: **[https://kazarmos.vercel.app/](https://kazarmos.vercel.app/)**
