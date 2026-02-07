# Scale-1M: Python Performance & Concurrency Lab

This project is a benchmarking laboratory designed to explore the limits of Python web frameworks, understand modern concurrency models, and learn how to utilize high-core-count machines (like Apple Silicon) to Their full potential.

The ultimate goal is to understand what it takes to scale a Python application to handle massive amounts of traffic (up to 1M requests, conceptually).

## 🧪 Experiments Conducted

### 1. The Raw Speed Test (FastAPI)
- **Framework:** FastAPI (ASGI)
- **Concept:** Baseline performance of a single-core Python process.
- **Result:** ~6,400 Requests Per Second (RPS) on a single core.
- **Lesson:** The Python GIL (Global Interpreter Lock) limits a single process to one CPU core, regardless of your hardware.

### 2. The Multiprocessing Jump
- **Command:** `uv run uvicorn main:app --workers 12`
- **Concept:** Bypassing the GIL by spawning multiple independent worker processes.
- **Result:** ~50,000+ RPS.
- **Lesson:** To utilize a 12-core Mac, you must run at least 12 workers. The OS distributes these processes across P-cores and E-cores.

### 3. Async vs. Sync (The Non-Blocking Power)
We compared two routes with a simulated 10ms database delay:
- **Async (`asyncio.sleep`):** Juggles thousands of waiting requests on a single thread.
- **Sync (`time.sleep`):** Blocks the worker thread entirely.
- **Observation:** Under high concurrency (`-c 1000 -p 10`), the Async route maintained ~48k RPS because workers could work while others were "sleeping." The Sync route dropped significantly due to thread-pool overhead.

### 4. Flask vs. FastAPI
- **FastAPI:** Non-blocking by nature.
- **Flask:** Synchronous (WSGI). One request per thread.
- **Observation:** Flask hits a natural "ceiling" determined by the number of available threads/workers, whereas FastAPI scales its capacity based on available memory and event-loop efficiency.

## 🛠 Tech Stack
- **Python 3.12+**
- **FastAPI:** Modern ASGI framework.
- **Flask:** Classic WSGI framework.
- **uv:** Ultra-fast Python package manager.
- **Uvicorn / Gunicorn:** ASGI/WSGI servers.
- **Autocannon:** Node.js-based benchmarking tool.

## 🚀 How to Run

### Setup
```bash
# Install dependencies
uv sync
```

### Running FastAPI (High Performance)
```bash
# Start with 12 workers
uv run uvicorn main:app --host 0.0.0.0 --port 8000 --workers 12
```

### Running Flask (Traditional)
```bash
uv run gunicorn -w 12 flask_app:app --bind 0.0.0.0:8001
```

### Benchmarking
```bash
# Basic test
autocannon -c 100 -d 30 -p 10 http://0.0.0.0:8000/async

# High pressure test (to see Async capacity)
autocannon -c 1000 -d 30 -p 10 http://0.0.0.0:8000/async
```

## 📖 Key Definitions
- **GIL (Global Interpreter Lock):** A mutex that protects access to Python objects, preventing multiple threads from executing Python bytecodes at once.
- **ASGI:** Asynchronous Server Gateway Interface (FastAPI/Uvicorn).
- **WSGI:** Web Server Gateway Interface (Flask/Gunicorn).
- **Pipelining (`-p`):** Sending multiple requests on a single connection without waiting for the previous response.
- **Concurrency (`-c`):** The number of virtual users hitting the server simultaneously.
