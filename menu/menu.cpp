
#include <iostream>
#include <cstdlib>
using namespace std;

int main() {
    int choice;

    do {
        cout << "\n========================================" << endl;
        cout << "              INDICFIND" << endl;
        cout << "     ALGORITHMIC INTELLIGENCE ENGINE" << endl;
        cout << "========================================" << endl;

        cout << "\n1. Searching Algorithms" << endl;
        cout << "2. Sorting Algorithms" << endl;
        cout << "3. String Matching Algorithms" << endl;
        cout << "4. Performance Analysis" << endl;
        cout << "5. Exit" << endl;

        cout << "\nEnter your choice: ";
        cin >> choice;

        switch (choice) {
            case 1:
                cout << "\nLaunching Searching Analyzer..." << endl;
                system("g++ \"D:/new vs code/IndicFind/analysis/search_comparison.cpp\" -o \"D:/new vs code/IndicFind/searching.exe\" && \"D:/new vs code/IndicFind/searching.exe\"");
                break;

            case 2:
                cout << "\nLaunching Sorting Analyzer..." << endl;
                system("g++ \"D:/new vs code/IndicFind/analysis/full_sorting_comparison.cpp\" -o \"D:/new vs code/IndicFind/sorting.exe\" && \"D:/new vs code/IndicFind/sorting.exe\"");
                break;

            case 3:
                cout << "\nLaunching String Matching Analyzer..." << endl;
                system("g++ \"D:/new vs code/IndicFind/analysis/string_matching_comparison.cpp\" -o \"D:/new vs code/IndicFind/string_matching.exe\" && \"D:/new vs code/IndicFind/string_matching.exe\"");
                break;

            case 4:
                cout << "\nPerformance Analysis selected." << endl;
                break;

            case 5:
                cout << "\nThank you for using IndicFind!" << endl;
                break;

            default:
                cout << "\nInvalid choice! Please try again." << endl;
        }

    } while (choice != 5);

    return 0;
}
