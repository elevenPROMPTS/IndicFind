
#include <iostream>
#include <vector>
#include <algorithm>
#include <chrono>
#include <limits>
using namespace std;
using namespace chrono;

struct Stats {
    long long comparisons = 0;
    long long operations = 0;
};

// 1. Bubble Sort
void bubbleSort(vector<int>& a, Stats& s) {
    int n = a.size();

    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            s.comparisons++;

            if (a[j] > a[j + 1]) {
                swap(a[j], a[j + 1]);
                s.operations++;
            }
        }
    }
}

// 2. Selection Sort
void selectionSort(vector<int>& a, Stats& s) {
    int n = a.size();

    for (int i = 0; i < n - 1; i++) {
        int minIndex = i;

        for (int j = i + 1; j < n; j++) {
            s.comparisons++;

            if (a[j] < a[minIndex]) {
                minIndex = j;
            }
        }

        if (minIndex != i) {
            swap(a[i], a[minIndex]);
            s.operations++;
        }
    }
}

// 3. Insertion Sort
void insertionSort(vector<int>& a, Stats& s) {
    int n = a.size();

    for (int i = 1; i < n; i++) {
        int key = a[i];
        int j = i - 1;

        while (j >= 0) {
            s.comparisons++;

            if (a[j] > key) {
                a[j + 1] = a[j];
                s.operations++;
                j--;
            } else {
                break;
            }
        }

        a[j + 1] = key;
    }
}

// 4. Merge Sort
void merge(vector<int>& a, int left, int mid,
           int right, Stats& s) {

    vector<int> L(a.begin() + left, a.begin() + mid + 1);
    vector<int> R(a.begin() + mid + 1, a.begin() + right + 1);

    int i = 0, j = 0, k = left;

    while (i < (int)L.size() && j < (int)R.size()) {
        s.comparisons++;

        if (L[i] <= R[j]) {
            a[k++] = L[i++];
        } else {
            a[k++] = R[j++];
        }

        s.operations++;
    }

    while (i < (int)L.size()) {
        a[k++] = L[i++];
        s.operations++;
    }

    while (j < (int)R.size()) {
        a[k++] = R[j++];
        s.operations++;
    }
}

void mergeSort(vector<int>& a, int left, int right, Stats& s) {
    if (left < right) {
        int mid = left + (right - left) / 2;

        mergeSort(a, left, mid, s);
        mergeSort(a, mid + 1, right, s);

        merge(a, left, mid, right, s);
    }
}

// 5. Quick Sort
int partition(vector<int>& a, int low, int high, Stats& s) {
    int pivot = a[high];
    int i = low - 1;

    for (int j = low; j < high; j++) {
        s.comparisons++;

        if (a[j] < pivot) {
            i++;
            swap(a[i], a[j]);
            s.operations++;
        }
    }

    swap(a[i + 1], a[high]);
    s.operations++;

    return i + 1;
}

void quickSort(vector<int>& a, int low, int high, Stats& s) {
    if (low < high) {
        int pi = partition(a, low, high, s);

        quickSort(a, low, pi - 1, s);
        quickSort(a, pi + 1, high, s);
    }
}

// 6. Heap Sort
void heapify(vector<int>& a, int n, int i, Stats& s) {
    int largest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;

    if (left < n) {
        s.comparisons++;

        if (a[left] > a[largest]) {
            largest = left;
        }
    }

    if (right < n) {
        s.comparisons++;

        if (a[right] > a[largest]) {
            largest = right;
        }
    }

    if (largest != i) {
        swap(a[i], a[largest]);
        s.operations++;

        heapify(a, n, largest, s);
    }
}

void heapSort(vector<int>& a, Stats& s) {
    int n = a.size();

    for (int i = n / 2 - 1; i >= 0; i--) {
        heapify(a, n, i, s);
    }

    for (int i = n - 1; i > 0; i--) {
        swap(a[0], a[i]);
        s.operations++;

        heapify(a, i, 0, s);
    }
}

// Performance measurement
template <typename Function>
long long measureTime(Function sortFunction) {
    auto start = high_resolution_clock::now();

    sortFunction();

    auto end = high_resolution_clock::now();

    return duration_cast<microseconds>(end - start).count();
}

int main() {
    int n;

    cout << "========================================\n";
    cout << "    INDICFIND FULL SORTING ANALYZER\n";
    cout << "========================================\n";

    cout << "\nEnter array size: ";

    if (!(cin >> n) || n <= 0 || n > 100000) {
        cout << "Invalid array size! Enter a number from 1 to 100000.\n";
        return 1;
    }

    vector<int> original(n);

    cout << "Enter " << n << " elements:\n";

    for (int i = 0; i < n; i++) {
        if (!(cin >> original[i])) {
            cout << "Invalid input! Please enter integers only.\n";
            return 1;
        }
    }

    vector<int> data[6];

    for (int i = 0; i < 6; i++) {
        data[i] = original;
    }

    Stats stats[6];
    long long times[6];

    times[0] = measureTime([&]() {
        bubbleSort(data[0], stats[0]);
    });

    times[1] = measureTime([&]() {
        selectionSort(data[1], stats[1]);
    });

    times[2] = measureTime([&]() {
        insertionSort(data[2], stats[2]);
    });

    times[3] = measureTime([&]() {
        mergeSort(data[3], 0, n - 1, stats[3]);
    });

    times[4] = measureTime([&]() {
        quickSort(data[4], 0, n - 1, stats[4]);
    });

    times[5] = measureTime([&]() {
        heapSort(data[5], stats[5]);
    });

    string names[6] = {
        "Bubble Sort",
        "Selection Sort",
        "Insertion Sort",
        "Merge Sort",
        "Quick Sort",
        "Heap Sort"
    };

    cout << "\n========== PERFORMANCE RESULTS ==========\n";
    cout << "\nAlgorithm       Comparisons   Operations   Time(us)\n";

    for (int i = 0; i < 6; i++) {
        cout << names[i];

        if (names[i].length() < 16)
            cout << "\t";

        cout << "\t" << stats[i].comparisons
             << "\t\t" << stats[i].operations
             << "\t\t" << times[i] << endl;
    }

    cout << "\n========== SORT VALIDATION ==========\n";

    for (int i = 0; i < 6; i++) {
        bool correct = is_sorted(data[i].begin(), data[i].end());

        cout << names[i] << ": "
             << (correct ? "PASS" : "FAIL") << endl;
    }

    cout << "\n========================================\n";

    return 0;
}
