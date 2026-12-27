
#include <iostream>
#include <string>
#include <vector>
#include <chrono>
#include <limits>
using namespace std;
using namespace chrono;

// Naive String Matching
int naiveSearch(string text, string pattern, int &comparisons) {
    int n = text.length();
    int m = pattern.length();
    int matches = 0;

    comparisons = 0;

    for (int i = 0; i <= n - m; i++) {
        int j;

        for (j = 0; j < m; j++) {
            comparisons++;

            if (text[i + j] != pattern[j]) {
                break;
            }
        }

        if (j == m) {
            matches++;
        }
    }

    return matches;
}

// Build LPS Array
vector<int> buildLPS(string pattern) {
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

// KMP String Matching
int kmpSearch(string text, string pattern, int &comparisons) {
    int n = text.length();
    int m = pattern.length();

    vector<int> lps = buildLPS(pattern);

    int i = 0, j = 0;
    int matches = 0;

    comparisons = 0;

    while (i < n) {
        comparisons++;

        if (text[i] == pattern[j]) {
            i++;
            j++;

            if (j == m) {
                matches++;
                j = lps[j - 1];
            }
        }
        else {
            if (j != 0) {
                j = lps[j - 1];
            }
            else {
                i++;
            }
        }
    }

    return matches;
}

int main() {
    string text, pattern;

    cout << "====================================" << endl;
    cout << "   INDICFIND STRING MATCH ANALYZER" << endl;
    cout << "====================================" << endl;

    cout << "\nEnter text: ";
    getline(cin, text);

    if (text.empty()) {
        cout << "Invalid input! Text cannot be empty." << endl;
        return 1;
    }

    cout << "Enter pattern: ";
    getline(cin, pattern);

    if (pattern.empty() || pattern.length() > text.length()) {
        cout << "\nInvalid pattern! Pattern must not be empty or longer than text." << endl;
        return 1;
    }

    int naiveComparisons = 0;
    int kmpComparisons = 0;

    auto start1 = high_resolution_clock::now();
    int naiveMatches = naiveSearch(text, pattern, naiveComparisons);
    auto end1 = high_resolution_clock::now();

    auto start2 = high_resolution_clock::now();
    int kmpMatches = kmpSearch(text, pattern, kmpComparisons);
    auto end2 = high_resolution_clock::now();

    auto naiveTime = duration_cast<microseconds>(end1 - start1).count();
    auto kmpTime = duration_cast<microseconds>(end2 - start2).count();

    cout << "\n========== RESULTS ==========" << endl;

    cout << "\nNaive String Matching:" << endl;
    cout << "Matches Found: " << naiveMatches << endl;
    cout << "Comparisons: " << naiveComparisons << endl;
    cout << "Execution Time: " << naiveTime << " microseconds" << endl;

    cout << "\nKMP String Matching:" << endl;
    cout << "Matches Found: " << kmpMatches << endl;
    cout << "Comparisons: " << kmpComparisons << endl;
    cout << "Execution Time: " << kmpTime << " microseconds" << endl;

    cout << "\n========== PERFORMANCE ==========" << endl;

    if (naiveComparisons > kmpComparisons) {
        cout << "KMP performed fewer character comparisons." << endl;
    }
    else if (naiveComparisons < kmpComparisons) {
        cout << "Naive performed fewer character comparisons." << endl;
    }
    else {
        cout << "Both algorithms performed equal comparisons." << endl;
    }

    cout << "\n====================================" << endl;

    return 0;
}
