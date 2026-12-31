# Distributed Honeypot with Parallel Log Analysis

**Python · TCP sockets · Threading · Open MPI · Web dashboard**

How do you count repeated login attempts when the same source appears on different sensors and different parts of a log? This project collects simulated login events from two local sensors, combines their records in one file, and checks whether parallel analysis produces the same report as a single process.

![Dashboard showing synthetic login activity, sensor distribution and top sources](dashboard-preview.png)

*Dashboard preview using synthetic data. The globe is decorative and does not show source locations.*

[Quick start](#quick-start) · [Architecture](#architecture) · [Benchmark](#benchmark) · [Troubleshooting](#troubleshooting)

> **Local lab only.** Use dummy credentials in an isolated Linux environment. The sensors imitate a login prompt, reject every attempt and never open a shell. The project stores submitted values in plaintext. Keep the services on loopback and do not publish logs, reports or real credentials.

## Quick start

Use a normal user account on Kali Linux or a Debian-based Linux desktop. Windows users can run the project inside a Linux VM. Run all commands from the repository root, where `dashboard.py` lives.

### 1. Get the code

Install Git and the system dependencies once.

```bash
sudo apt update
sudo apt install -y git python3 python3-pip python3-venv python3-dev build-essential openmpi-bin libopenmpi-dev
```

Clone the repository and navigate to the project directory.

```bash
git clone https://github.com/meer-tanveer/distributed-honeypot.git
cd distributed-honeypot
```

Alternatively, use **Code → Download ZIP**, extract it and open a terminal inside the extracted folder. Skip the clone commands in that case.

### 2. Create the Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -c "from mpi4py import MPI; import matplotlib; print(MPI.Get_library_version())"
```

The last command should print the installed MPI library version. The HTML, CSS and JavaScript are embedded in `dashboard.py`. No Node.js build or separate web server is needed.

### 3. Run the local demo

Open three terminal tabs in the same repository folder. Each tab has its own shell, so activate the environment in each one.

**Terminal 1 — Collector and sensors**

```bash
source .venv/bin/activate
python run_all.py
```

Wait for the collector and both sensors to start. Leave this terminal open. The launcher already starts both copies of `sensor.py` and the collector.

**Terminal 2 — Dashboard**

```bash
source .venv/bin/activate
python dashboard.py
```

Open the printed localhost URL in the same VM if the browser does not open automatically. The port changes between runs. An empty dashboard is normal before the first events arrive.

**Terminal 3 — Local test data**

```bash
source .venv/bin/activate
python attacker_sim.py --attempts 600 --delay 0.3
```

The included simulator connects to the project's loopback sensors. Watch **Overview** for rising counts, search the latest 200 records in **Event log**, and inspect **Rankings** and **Alerts**. Repeated runs append to the existing log.

To stop, let the simulator finish, wait for the event count to settle, then press **Ctrl+C** in the dashboard and launcher terminals. Closing the browser alone does not stop the server.

## Architecture

```mermaid
flowchart LR
    A[Local simulator] --> B[Sensor s1 · 2323]
    A --> C[Sensor s2 · 2324]
    B -->|TCP / JSON| D[Collector · 5000]
    C -->|TCP / JSON| D
    D --> E[honeypot.log]
    E --> F[Web dashboard]
    E --> G[Serial analyzer]
    E --> H[MPI ranks]
    H --> I[Rank 0 report]
```

The demo runs separate processes on **one VM**. TCP sockets connect the services over localhost. Each sensor queues events for a forwarding thread. The collector checks its buffer every half second and releases its lock before writing a batch to disk.

The dashboard polls the Python server about once a second. It remembers the last file position and reads new complete lines. **Sensors observed** counts sensors present in the log, not a live health check.

### Why counts merge before alerts

An IP triggers an alert at **10 or more attempts in one fixed 60-second window** across sensors. If four MPI ranks each count three attempts for the same IP and minute, no rank reaches ten by itself. The reduction combines them into twelve, so rank 0 flags the IP. Bursts that cross a minute boundary can go undetected.

## Benchmark

For a quick check, stop generating events and run **Analysis → Serial**, then **MPI** on the same stable log. For a larger test, generate a separate dataset in an activated terminal. This command creates or replaces `big.log`.

```bash
python generate_big_log.py --lines 1000000 --out big.log
python benchmark.py big.log --procs 1 2 4 --repeats 3
```

You can also enter `big.log` in the dashboard's **Analysis → Benchmark** tab and click **Run Benchmark** after generating the file. On a small VM, start with 100,000 lines. The generator defaults to three synthetic sensors, separate from the two live sensors.

To run the analyzers individually:

```bash
python analyze_serial.py big.log
mpirun -n 4 --oversubscribe python analyze_mpi.py big.log
```

Each rank reads its own byte range and completes any record that begins in that range. The next rank skips the partial record. All ranks use the same counting logic as the serial analyzer. The benchmark checks every MPI report against the serial report and stops on a mismatch.

### Recorded demo results

The presentation demo used **4,098 simulated attempts** in `honeypot.log`. These are medians of three runs per configuration, not measurements of the million-line dataset.

| Mode | Time (ms) | Speedup | Efficiency |
|:---|---:|---:|---:|
| Serial | 20 | 1.00× | 100% |
| MPI, 1 process | 23 | 0.85× | 85% |
| MPI, 2 processes | 12 | 1.57× | 79% |
| MPI, 4 processes | 9 | 2.25× | 56% |

**Speedup** = serial time / parallel time. **Efficiency** = speedup / process count. The program uses unrounded timings. The timer excludes MPI process launch. VM resources, storage and communication overhead affect performance, so speedup varies.

## Repository guide

| File | Responsibility |
|---|---|
| `run_all.py` | Starts the collector and two sensors |
| `sensor.py` | Handles concurrent simulated login sessions |
| `collector.py` | Validates records and writes batches |
| `attacker_sim.py` | Generates local test sessions |
| `common.py` | Shares counting, reporting and incremental reading logic |
| `dashboard.py` | Serves the browser interface and runs analysis jobs |
| `analyze_serial.py` | Computes the single-process reference report |
| `analyze_mpi.py` | Partitions the file and merges partial results |
| `generate_big_log.py` | Creates a synthetic benchmark dataset |
| `benchmark.py` | Checks report equality and compares timings |

Generated files include `honeypot.log`, `big.log`, `results_serial.json`, `results_mpi.json`, `benchmark.json` and `benchmark.png`. Keep them local. Sensor queues have finite capacity and pending events can be lost on abrupt shutdown.

## Troubleshooting

| Symptom | First check |
|---|---|
| Module not found | Activate `.venv` in the current tab and rerun the requirements install. |
| Address already in use | Stop the previous launcher before starting a new one. |
| No events | Check both sensor startup messages in the launcher output and run the local simulator. |
| Browser did not open | Run `python dashboard.py --no-browser` and open the printed URL inside the VM. |
| MPI command missing | Install `openmpi-bin` and check `mpirun --version`. |
| Reports differ | Stop writes to the input file or use a fixed synthetic dataset. |
| Chart fails to display | Check the terminal output and open the generated `benchmark.png` locally. |

## Project context

A semester project for Parallel and Distributed Computing. The implementation demonstrates concurrent collection, synchronization and data parallelism in a controlled environment.

