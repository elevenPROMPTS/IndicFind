
#include <iostream>
#include <algorithm>
#include <chrono>
#include <limits>
using namespace std;
using namespace chrono;

// Linear Search
int linearSearch(int arr[], int n, int target, int &comparisons) {
    comparisons = 0;

    for (int i = 0; i < n; i++) {
        comparisons++;

        if (arr[i] == target)
            return i;
    }

    return -1;
}

// Binary Search
int binarySearch(int arr[], int n, int target, int &comparisons) {
    int low = 0;
    int high = n - 1;
    comparisons = 0;

    while (low <= high) {
        int mid = low + (high - low) / 2;
        comparisons++;

        if (arr[mid] == target)
            return mid;
        else if (arr[mid] < target)
            low = mid + 1;
        else
            high = mid - 1;
    }

    return -1;
}

int main() {
    int n, target;

    cout << "====================================\n";
    cout << "          INDICFIND\n";
    cout << "      PERFORMANCE ANALYZER\n";
    cout << "====================================\n";

    // Validate array size
    cout << "\nEnter array size: ";

    if (!(cin >> n) || n <= 0) {
        cout << "Invalid array size! Enter a positive integer.\n";
        return 1;
    }

    int *arr = new int[n];

    // Validate array elements
    cout << "Enter " << n << " elements:\n";

    for (int i = 0; i < n; i++) {
        if (!(cin >> arr[i])) {
            cout << "Invalid input! Please enter integers only.\n";
            delete[] arr;
            return 1;
        }
    }

    // Sort array for Binary Search
    sort(arr, arr + n);

    cout << "\nSorted Array: ";

    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }

    // Validate target
    cout << "\n\nEnter target element: ";

    if (!(cin >> target)) {
        cout << "Invalid target! Please enter an integer.\n";
        delete[] arr;
        return 1;
    }

    int linearComparisons, binaryComparisons;

    auto linearStart = high_resolution_clock::now();
    int linearResult = linearSearch(arr, n, target, linearComparisons);
    auto linearEnd = high_resolution_clock::now();

    auto binaryStart = high_resolution_clock::now();
    int binaryResult = binarySearch(arr, n, target, binaryComparisons);
    auto binaryEnd = high_resolution_clock::now();

    double linearTime =
        duration<double, micro>(linearEnd - linearStart).count();

    double binaryTime =
        duration<double, micro>(binaryEnd - binaryStart).count();

    cout << "\n========== RESULTS ==========\n";

    cout << "\nLinear Search:";
    cout << "\nComparisons: " << linearComparisons;
    cout << "\nResult: " << (linearResult != -1 ? "Found" : "Not Found");
    cout << "\nExecution Time: " << linearTime << " microseconds";

    cout << "\n\nBinary Search:";
    cout << "\nComparisons: " << binaryComparisons;
    cout << "\nResult: " << (binaryResult != -1 ? "Found" : "Not Found");
    cout << "\nExecution Time: " << binaryTime << " microseconds";

    cout << "\n\n========== COMPARISON ==========\n";

    if (linearComparisons < binaryComparisons)
        cout << "Linear Search used fewer comparisons.";
    else if (binaryComparisons < linearComparisons)
        cout << "Binary Search used fewer comparisons.";
    else
        cout << "Both used equal comparisons.";

    cout << "\n====================================\n";

    delete[] arr;

    return 0;
}
