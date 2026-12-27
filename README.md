
# IndicFind

### An Algorithmic Search and Intelligence Engine

IndicFind is a C++ and Python-based project that implements, analyzes, and compares different algorithms through an interactive graphical interface.

The project demonstrates how different algorithms perform using comparison counts and measured execution time.

---

## Performance Dashboard

![IndicFind Performance Dashboard](docs/images/performance-dashboard.webp)

---

## Features

- Implementation of searching algorithms.
- Implementation of sorting algorithms.
- String matching algorithm analysis.
- Comparison of algorithm performance.
- Execution-time measurement.
- Interactive graphical user interface.
- Centralized performance dashboard.
- Visual comparison through charts.

## Algorithms Implemented

### 1. Searching Algorithms
- Linear Search
- Binary Search

### 2. Sorting Algorithms
- Bubble Sort
- Heap Sort
- Insertion Sort
- Merge Sort
- Quick Sort
- Selection Sort

### 3. String Matching Algorithms
- Naive String Matching
- Knuth-Morris-Pratt (KMP)

**Total: 10 algorithms**

---

## Technology Stack

| Technology | Purpose |
|---|---|
| C++ | Algorithm implementation |
| Python | GUI and integration |
| CustomTkinter | Graphical interface |
| Matplotlib | Performance visualization |
| Git | Version control |
| GitHub | Project hosting |

---

## Project Structure

```text
IndicFind/
│
├── algorithms/
├── analysis/
├── docs/
│   └── images/
│       └── performance-dashboard.webp
│
├── gui/
│   ├── main.py
│   ├── performance_dashboard.py
│   ├── results_manager.py
│   ├── searching_gui.py
│   ├── sorting_gui.py
│   └── string_matching_gui.py
│
├── menu/
├── searching/
├── sorting/
├── string_matching/
│
├── main.cpp
├── README.md
└── .gitignore
```

---

## Installation and Execution

### Requirements
- Python
- C++ compiler
- CustomTkinter
- Matplotlib

### Install Python dependencies

```bash
pip install customtkinter matplotlib
```

### Run IndicFind

Open the project directory and execute:

```bash
cd gui
python main.py
```

---

## Performance Analysis

IndicFind evaluates algorithms using:

- Number of comparisons
- Execution time
- Algorithm performance comparison
- Graphical performance visualization

The dashboard presents the results of all three modules in one place.

**Note:** Execution times are measured experimentally and can vary depending on hardware, input size, and measurement overhead. They should not be treated as universal benchmarks.

---

## Project Status

Core development completed.

All 10 implemented algorithms have been integrated into the analysis workflow.

---

## Author

**Aditya Khandayataray**

B.Tech – Computer Science and Engineering (AI & ML)

VSSUT, Burla

GitHub: [elevenPROMPTS](https://github.com/elevenPROMPTS)

---

*Built as an individual Design and Analysis of Algorithms (DAA) project.*
