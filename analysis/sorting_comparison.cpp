
#include <iostream>
#include <chrono>
using namespace std;
using namespace chrono;

// Bubble Sort
void bubbleSort(int arr[], int n, int &comparisons, int &operations) {
    comparisons = 0;
    operations = 0;

    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            comparisons++;

            if (arr[j] > arr[j + 1]) {
                swap(arr[j], arr[j + 1]);
                operations++;
            }
        }
    }
}

// Selection Sort
void selectionSort(int arr[], int n, int &comparisons, int &operations) {
    comparisons = 0;
    operations = 0;

    for (int i = 0; i < n - 1; i++) {
        int minIndex = i;

        for (int j = i + 1; j < n; j++) {
            comparisons++;

            if (arr[j] < arr[minIndex]) {
                minIndex = j;
            }
        }

        if (minIndex != i) {
            swap(arr[i], arr[minIndex]);
            operations++;
        }
    }
}

// Insertion Sort
void insertionSort(int arr[], int n, int &comparisons, int &operations) {
    comparisons = 0;
    operations = 0;

    for (int i = 1; i < n; i++) {
        int key = arr[i];
        int j = i - 1;

        while (j >= 0) {
            comparisons++;

            if (arr[j] > key) {
                arr[j + 1] = arr[j];
                operations++;
                j--;
            } else {
                break;
            }
        }

        arr[j + 1] = key;
    }
}

int main() {
    int n;

    cout << "====================================\n";
    cout << "          INDICFIND\n";
    cout << "     SORTING PERFORMANCE ANALYZER\n";
    cout << "====================================\n";

    cout << "\nEnter array size: ";
    cin >> n;

    if (n <= 0) {
        cout << "Invalid array size!";
        return 0;
    }

    int* original = new int[n];
    int* bubble = new int[n];
    int* selection = new int[n];
    int* insertion = new int[n];

    cout << "Enter " << n << " elements:\n";

    for (int i = 0; i < n; i++) {
        cin >> original[i];

        bubble[i] = original[i];
        selection[i] = original[i];
        insertion[i] = original[i];
    }

    int bc, bo, sc, so, ic, io;

    // Bubble Sort timing
    auto start = high_resolution_clock::now();
    bubbleSort(bubble, n, bc, bo);
    auto end = high_resolution_clock::now();
    double bubbleTime = duration<double, micro>(end - start).count();

    // Selection Sort timing
    start = high_resolution_clock::now();
    selectionSort(selection, n, sc, so);
    end = high_resolution_clock::now();
    double selectionTime = duration<double, micro>(end - start).count();

    // Insertion Sort timing
    start = high_resolution_clock::now();
    insertionSort(insertion, n, ic, io);
    end = high_resolution_clock::now();
    double insertionTime = duration<double, micro>(end - start).count();

    cout << "\n========== RESULTS ==========\n";

    cout << "\nBubble Sort:";
    cout << "\nComparisons: " << bc;
    cout << "\nSwaps: " << bo;
    cout << "\nTime: " << bubbleTime << " microseconds";

    cout << "\n\nSelection Sort:";
    cout << "\nComparisons: " << sc;
    cout << "\nSwaps: " << so;
    cout << "\nTime: " << selectionTime << " microseconds";

    cout << "\n\nInsertion Sort:";
    cout << "\nComparisons: " << ic;
    cout << "\nShifts: " << io;
    cout << "\nTime: " << insertionTime << " microseconds";

    cout << "\n\n========== SORTED ARRAYS ==========\n";

    cout << "\nBubble: ";
    for (int i = 0; i < n; i++) cout << bubble[i] << " ";

    cout << "\nSelection: ";
    for (int i = 0; i < n; i++) cout << selection[i] << " ";

    cout << "\nInsertion: ";
    for (int i = 0; i < n; i++) cout << insertion[i] << " ";

    cout << "\n\n====================================\n";

    delete[] original;
    delete[] bubble;
    delete[] selection;
    delete[] insertion;

    return 0;
}
