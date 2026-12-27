
#include <iostream>
#include <ctime>
#include <vector>
#include <algorithm>
#include <iomanip>

using namespace std;

const int BATCHES = 10;
const int RUNS_PER_BATCH = 100000;

void partition(int arr[], int low, int high,
               int &pivotIndex,
               long long &comparisons,
               long long &swaps) {

    int pivot = arr[high];
    int i = low - 1;

    for (int j = low; j < high; j++) {
        comparisons++;

        if (arr[j] < pivot) {
            i++;
            swap(arr[i], arr[j]);
            swaps++;
        }
    }

    swap(arr[i + 1], arr[high]);
    swaps++;

    pivotIndex = i + 1;
}

void quickSort(int arr[], int low, int high,
               long long &comparisons,
               long long &swaps) {

    if (low < high) {
        int pivotIndex;

        partition(arr, low, high, pivotIndex,
                  comparisons, swaps);

        quickSort(arr, low, pivotIndex - 1,
                  comparisons, swaps);

        quickSort(arr, pivotIndex + 1, high,
                  comparisons, swaps);
    }
}

int main() {

    int n;
    cin >> n;

    if (n <= 0)
        return 1;

    vector<int> original(n);

    for (int i = 0; i < n; i++)
        cin >> original[i];

    long long comparisons = 0;
    long long swaps = 0;

    double totalNanoseconds = 0.0;

    volatile long long benchmarkSink = 0;

    for (int batch = 0; batch < BATCHES; batch++) {

        vector<vector<int>> work(RUNS_PER_BATCH, original);

        clock_t start = clock();

        for (int run = 0; run < RUNS_PER_BATCH; run++) {

            long long currentComparisons = 0;
            long long currentSwaps = 0;

            quickSort(work[run].data(), 0, n - 1,
                      currentComparisons, currentSwaps);

            benchmarkSink += work[run][n - 1];

            if (batch == 0 && run == 0) {
                comparisons = currentComparisons;
                swaps = currentSwaps;
            }
        }

        clock_t stop = clock();

        double batchTime =
            (static_cast<double>(stop - start)
             / CLOCKS_PER_SEC) * 1000000000.0;

        totalNanoseconds += batchTime;
    }

    double averageTime =
        totalNanoseconds / (BATCHES * RUNS_PER_BATCH);

    vector<int> sorted = original;

    long long finalComparisons = 0;
    long long finalSwaps = 0;

    quickSort(sorted.data(), 0, n - 1,
              finalComparisons, finalSwaps);

    cout << comparisons << " "
         << swaps << " "
         << fixed << setprecision(3)
         << averageTime;

    for (int i = 0; i < n; i++)
        cout << " " << sorted[i];

    cout << endl;

    return 0;
}
