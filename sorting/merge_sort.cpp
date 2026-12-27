#include <iostream>
#include <chrono>
#include <vector>
#include <algorithm>
#include <iomanip>
using namespace std;
using namespace chrono;

const int BATCHES = 10;
const int RUNS_PER_BATCH = 1000;

void merge(int arr[], int temp[], int left, int mid, int right,
           long long &comparisons) {

    int i = left, j = mid + 1, k = left;

    while (i <= mid && j <= right) {
        comparisons++;

        if (arr[i] <= arr[j])
            temp[k++] = arr[i++];
        else
            temp[k++] = arr[j++];
    }

    while (i <= mid)
        temp[k++] = arr[i++];

    while (j <= right)
        temp[k++] = arr[j++];

    for (int p = left; p <= right; p++)
        arr[p] = temp[p];
}

void mergeSort(int arr[], int temp[], int left, int right,
               long long &comparisons) {

    if (left < right) {
        int mid = left + (right - left) / 2;

        mergeSort(arr, temp, left, mid, comparisons);
        mergeSort(arr, temp, mid + 1, right, comparisons);

        merge(arr, temp, left, mid, right, comparisons);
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
    double totalNanoseconds = 0.0;

    volatile long long benchmarkSink = 0;

    for (int batch = 0; batch < BATCHES; batch++) {

        vector<vector<int> > work(RUNS_PER_BATCH, original);
        vector<int> temp(n);

        auto start = steady_clock::now();

        for (int run = 0; run < RUNS_PER_BATCH; run++) {

            long long currentComparisons = 0;

            mergeSort(
                work[run].data(),
                temp.data(),
                0,
                n - 1,
                currentComparisons
            );

            benchmarkSink += work[run][n - 1];

            if (batch == 0 && run == 0)
                comparisons = currentComparisons;
        }

        auto stop = steady_clock::now();

        totalNanoseconds +=
            duration<double, nano>(stop - start).count();
    }

    double averageTime =
        totalNanoseconds / (BATCHES * RUNS_PER_BATCH);

    vector<int> sorted = original;
    vector<int> temp(n);

    long long finalComparisons = 0;

    mergeSort(
        sorted.data(), temp.data(),
        0, n - 1, finalComparisons
    );

    cout << comparisons << " "
         << 0 << " "
         << fixed << setprecision(3) << averageTime;

    for (int i = 0; i < n; i++)
        cout << " " << sorted[i];

    cout << endl;

    return 0;
}