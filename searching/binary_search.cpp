#include <iostream>
#include <chrono>
#include <algorithm>
using namespace std;
using namespace chrono;

const int BATCHES = 10;
const int RUNS_PER_BATCH = 100000;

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
    cin >> n;

    if (n <= 0)
        return 1;

    int* arr = new int[n];

    for (int i = 0; i < n; i++)
        cin >> arr[i];

    cin >> target;

    // Sorting happens outside the benchmark.
    sort(arr, arr + n);

    // Get correct result and comparisons once.
    int comparisons = 0;
    int result = binarySearch(arr, n, target, comparisons);

    // Warm-up.
    int warmupComparisons = 0;
    binarySearch(arr, n, target, warmupComparisons);

    volatile long long benchmarkSink = 0;
    double totalBatchTime = 0.0;

    for (int batch = 0; batch < BATCHES; batch++) {
        long long resultSum = 0;

        auto start = steady_clock::now();

        for (int i = 0; i < RUNS_PER_BATCH; i++) {
            resultSum += binarySearch(
                arr, n, target, comparisons
            );
        }

        auto stop = steady_clock::now();

        benchmarkSink = resultSum;

        double batchTime =
            duration<double, nano>(stop - start).count();

        totalBatchTime += batchTime;
    }

    double averageTime =
        totalBatchTime / (BATCHES * RUNS_PER_BATCH);

    cout << result << " "
         << comparisons << " "
         << averageTime << endl;

    delete[] arr;

    return 0;
}