
#include <iostream>
using namespace std;

int binarySearch(int arr[], int n, int target) {

    int low = 0;
    int high = n - 1;
    int comparisons = 0;

    while (low <= high) {

        int mid = low + (high - low) / 2;

        comparisons++;

        if (arr[mid] == target) {
            cout << "Comparisons: " << comparisons << endl;
            return mid;
        }

        else if (arr[mid] < target) {
            low = mid + 1;
        }

        else {
            high = mid - 1;
        }
    }

    cout << "Comparisons: " << comparisons << endl;
    return -1;
}

int main() {

    cout << "==================================" << endl;
    cout << "          INDICFIND" << endl;
    cout << "          Binary Search" << endl;
    cout << "==================================" << endl;

    int arr[] = {10, 20, 30, 40, 50};
    int n = 5;

    int target;

    cout << "\nSorted Array: ";

    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }

    cout << "\n\nEnter element to search: ";
    cin >> target;

    int result = binarySearch(arr, n, target);

    if (result != -1) {
        cout << "Element found at index: " << result << endl;
    }
    else {
        cout << "Element not found!" << endl;
    }

    cout << "==================================" << endl;

    return 0;
}
