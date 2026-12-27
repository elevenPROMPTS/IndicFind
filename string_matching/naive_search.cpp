
#include <iostream>
#include <string>
using namespace std;

int main() {
    string text, pattern;

    getline(cin, text);
    getline(cin, pattern);

    int n = text.length();
    int m = pattern.length();

    if (m == 0 || m > n) {
        cout << "0 0";
        return 0;
    }

    int comparisons = 0;
    int matches = 0;

    for (int i = 0; i <= n - m; i++) {
        int j;

        for (j = 0; j < m; j++) {
            comparisons++;

            if (text[i + j] != pattern[j]) {
                break;
            }
        }

        if (j == m) {
            cout << i << " ";
            matches++;
        }
    }

    cout << "\n" << matches << " " << comparisons;

    return 0;
}
