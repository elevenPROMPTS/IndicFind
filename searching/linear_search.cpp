
#include <iostream>
using namespace std;

int linearSearch(int arr[], int n, int target) {

    int comparisons = 0;

    for (int i = 0; i < n; i++) {

        comparisons++;

        if (arr[i] == target) {
            cout << "Comparisons: " << comparisons << endl;
            return i;
        }
    }

    cout << "Comparisons: " << comparisons << endl;
    return -1;
}

int main() {

    cout << "==================================" << endl;
    cout << "          INDICFIND" << endl;
    cout << "         Linear Search" << endl;
    cout << "==================================" << endl;

    int arr[] = {10, 25, 30, 45, 50};
    int n = 5;

    int target;

    cout << "\nArray: ";
    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }

    cout << "\n\nEnter element to search: ";
    cin >> target;

    int result = linearSearch(arr, n, target);

    if (result != -1) {
        cout << "Element found at index: " << result << endl;
    }
    else {
        cout << "Element not found!" << endl;
    }

    cout << "==================================" << endl;

    return 0;
}
