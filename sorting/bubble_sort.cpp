
#include <iostream>
#include <ctime>
#include <vector>
#include <algorithm>
#include <iomanip>

using namespace std;

const int BATCHES = 10;
const int RUNS_PER_BATCH = 100000;

void bubbleSort(int arr[], int n,
                long long &comparisons,
                long long &swaps) {

    comparisons = 0;
    swaps = 0;

    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            comparisons++;

            if (arr[j] > arr[j + 1]) {
                swap(arr[j], arr[j + 1]);
                swaps++;
            }
        }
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

        vector<vector<int> > work(RUNS_PER_BATCH, original);

        clock_t start = clock();

        for (int run = 0; run < RUNS_PER_BATCH; run++) {

            long long currentComparisons = 0;
            long long currentSwaps = 0;

            bubbleSort(
                work[run].data(),
                n,
                currentComparisons,
                currentSwaps
            );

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

    bubbleSort(
        sorted.data(),
        n,
        finalComparisons,
        finalSwaps
    );

    cout << comparisons << " "
         << swaps << " "
         << fixed << setprecision(3)
         << averageTime;

    for (int i = 0; i < n; i++)
        cout << " " << sorted[i];

    cout << endl;

    return 0;
}
