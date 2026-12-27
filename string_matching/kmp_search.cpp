
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// Build LPS array
vector<int> buildLPS(const string& pattern) {
    int m = pattern.length();
    vector<int> lps(m, 0);

    int len = 0;
    int i = 1;

    while (i < m) {
        if (pattern[i] == pattern[len]) {
            len++;
            lps[i] = len;
            i++;
        }
        else {
            if (len != 0) {
                len = lps[len - 1];
            }
            else {
                lps[i] = 0;
                i++;
            }
        }
    }

    return lps;
}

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

    vector<int> lps = buildLPS(pattern);

    int i = 0;
    int j = 0;

    int comparisons = 0;
    int matches = 0;

    while (i < n) {
        comparisons++;

        if (text[i] == pattern[j]) {
            i++;
            j++;
        }

        if (j == m) {
            cout << i - j << " ";
            matches++;
            j = lps[j - 1];
        }
        else if (i < n && text[i] != pattern[j]) {
            if (j != 0) {
                j = lps[j - 1];
            }
            else {
                i++;
            }
        }
    }

    cout << "\n" << matches << " " << comparisons;

    return 0;
}
