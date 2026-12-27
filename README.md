
# IndicFind
### An Algorithmic Search and Intelligence Engine

IndicFind is an individual **Design and Analysis of Algorithms (DAA)** project developed to implement, visualize, analyze and compare the performance of fundamental algorithms through an interactive graphical interface.

The project combines C++ algorithm implementations with a Python-based GUI to provide an environment for experimenting with algorithms and understanding their performance.

---

## Features

- Interactive graphical user interface.
- Algorithm execution and performance analysis.
- Comparison of algorithm execution times.
- Comparison of operation and character counts.
- Graphical performance visualization.
- Centralized Performance Dashboard.
- Modular implementation of algorithms using C++.

---

## Core Modules

### 1. Searching Algorithms
- Linear Search
- Binary Search

Metrics:
- Number of comparisons
- Average execution time
- Search result index

### 2. Sorting Algorithms
- Bubble Sort
- Heap Sort
- Insertion Sort
- Merge Sort
- Quick Sort
- Selection Sort

Metrics:
- Number of comparisons
- Swaps or shifts
- Average execution time
- Sorted output

### 3. String Matching Algorithms
- Naive String Matching
- Knuth-Morris-Pratt (KMP)

Metrics:
- Number of matches
- Match indices
- Character comparisons
- Execution time

### 4. Performance Dashboard

A centralized dashboard that brings together the results of all three modules and presents algorithm performance information.

Total implemented algorithms: **10**

---

## Technologies Used

| Technology | Purpose |
|---|---|
| C++ | Algorithm implementation |
| Python | GUI development and integration |
| CustomTkinter | Graphical user interface |
| Matplotlib | Performance charts |
| Git | Version control |
| GitHub | Project hosting |

---

## Project Structure

```text
IndicFind/
│
├── gui/
│   ├── main.py
│   ├── searching_gui.py
│   ├── sorting_gui.py
│   ├── string_matching_gui.py
│   ├── performance_dashboard.py
│   └── results_manager.py
│
├── searching/
│   ├── linear_search.cpp
│   ├── linear_search.exe
│   ├── binary_search.cpp
│   └── binary_search.exe
│
├── sorting/
│   ├── bubble_sort.cpp
│   ├── heap_sort.cpp
│   ├── insertion_sort.cpp
│   ├── merge_sort.cpp
│   ├── quick_sort.cpp
│   ├── selection_sort.cpp
│   └── corresponding executable files
│
├── string_matching/
│   ├── naive_search.cpp
│   ├── naive_search.exe
│   ├── kmp_search.cpp
│   └── kmp_search.exe
│
└── README.md
```

---

## Installation and Setup

### Requirements
- Python 3
- C++ compiler (G++)
- CustomTkinter
- Matplotlib

### Install Python Dependencies

```bash
pip install customtkinter matplotlib
```

### Compile C++ Programs

Compile each C++ source file into its corresponding executable.

Example:

```bash
g++ searching/linear_search.cpp -o searching/linear_search.exe
g++ searching/binary_search.cpp -o searching/binary_search.exe
```

Compile the remaining sorting and string matching programs similarly.

### Run IndicFind

Navigate to the GUI directory:

```bash
cd gui
python main.py
```

---

## How to Use

1. Launch IndicFind using `main.py`.
2. Select the desired analyzer from the main menu.
3. Enter the required input.
4. Run the algorithm comparison.
5. View execution results and performance charts.
6. Open the Performance Dashboard to review results from all modules.
7. Use the Refresh option after running an analyzer to update the dashboard.

---

## Performance Analysis

IndicFind evaluates algorithms using measurable performance metrics, including:

- Comparisons
- Swaps and shifts
- Character comparisons
- Execution time
- Matching results

Execution times are dependent on hardware, compiler optimization, input size and system conditions. Results should be interpreted as experimental measurements rather than universal benchmarks.

---

## Project Information

**Project Name:** IndicFind

**Domain:** Design and Analysis of Algorithms

**Project Type:** Individual Project

**Programming Languages:** C++ and Python

**Project Status:** Core Development Completed

---

## Future Improvements

- Advanced algorithm visualization.
- More searching and sorting algorithms.
- Additional string matching techniques.
- Space complexity analysis.
- Support for larger datasets.
- Exportable performance reports.

---

## Author

Developed as an individual academic and portfolio project.

**IndicFind — Explore Algorithms. Measure Performance. Understand Efficiency.**
