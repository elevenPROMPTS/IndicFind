#include <iostream>
#include <chrono>
using namespace std;
using namespace chrono;

const int BATCHES = 10;
const int RUNS_PER_BATCH = 100000;

int linearSearch(int arr[], int n, int target, int &comparisons) {
    comparisons = 0;

    for (int i = 0; i < n; i++) {
        comparisons++;

        if (arr[i] == target)
            return i;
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

    // Get the correct result and comparison count once.
    int comparisons = 0;
    int result = linearSearch(arr, n, target, comparisons);

    // Warm-up run.
    int warmupComparisons = 0;
    linearSearch(arr, n, target, warmupComparisons);

    volatile int benchmarkTarget = target;
    volatile long long benchmarkSink = 0;

    double totalBatchTime = 0.0;

    // Run multiple independent benchmark batches.
    for (int batch = 0; batch < BATCHES; batch++) {

        long long resultSum = 0;

        auto start = steady_clock::now();

        for (int i = 0; i < RUNS_PER_BATCH; i++) {
            resultSum += linearSearch(
                arr, n, benchmarkTarget, comparisons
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