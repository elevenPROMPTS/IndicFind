
#include <iostream>
#include <cstdlib>
#include <limits>
using namespace std;

int main() {
    int choice = 0;

    do {
        cout << "\n========================================" << endl;
        cout << "       INDICFIND PERFORMANCE DASHBOARD" << endl;
        cout << "========================================" << endl;

        cout << "\nSelect Analysis Module:" << endl;
        cout << "1. Searching Performance" << endl;
        cout << "2. Sorting Performance" << endl;
        cout << "3. String Matching Performance" << endl;
        cout << "4. Run All Analyzers" << endl;
        cout << "5. Return to Main Menu" << endl;

        cout << "\nEnter your choice: ";

        if (!(cin >> choice)) {
            cin.clear();
            cin.ignore(numeric_limits<streamsize>::max(), '\n');

            cout << "\nInvalid input! Enter a number from 1 to 5." << endl;
            continue;
        }

        switch (choice) {
            case 1:
                cout << "\nLaunching Searching Analysis..." << endl;
                system("g++ \"D:/new vs code/IndicFind/analysis/search_comparison.cpp\" -o \"D:/new vs code/IndicFind/searching.exe\" && \"D:/new vs code/IndicFind/searching.exe\"");
                break;

            case 2:
                cout << "\nLaunching Sorting Analysis..." << endl;
                system("g++ \"D:/new vs code/IndicFind/analysis/full_sorting_comparison.cpp\" -o \"D:/new vs code/IndicFind/sorting.exe\" && \"D:/new vs code/IndicFind/sorting.exe\"");
                break;

            case 3:
                cout << "\nLaunching String Matching Analysis..." << endl;
                system("g++ \"D:/new vs code/IndicFind/analysis/string_matching_comparison.cpp\" -o \"D:/new vs code/IndicFind/string_matching.exe\" && \"D:/new vs code/IndicFind/string_matching.exe\"");
                break;

            case 4:
                cout << "\nRunning All Performance Analyzers..." << endl;

                cout << "\n========== SEARCHING ==========" << endl;
                system("g++ \"D:/new vs code/IndicFind/analysis/search_comparison.cpp\" -o \"D:/new vs code/IndicFind/searching.exe\" && \"D:/new vs code/IndicFind/searching.exe\"");

                cout << "\n========== SORTING ==========" << endl;
                system("g++ \"D:/new vs code/IndicFind/analysis/full_sorting_comparison.cpp\" -o \"D:/new vs code/IndicFind/sorting.exe\" && \"D:/new vs code/IndicFind/sorting.exe\"");

                cout << "\n========== STRING MATCHING ==========" << endl;
                system("g++ \"D:/new vs code/IndicFind/analysis/string_matching_comparison.cpp\" -o \"D:/new vs code/IndicFind/string_matching.exe\" && \"D:/new vs code/IndicFind/string_matching.exe\"");

                break;

            case 5:
                cout << "\nReturning to IndicFind Main Menu..." << endl;
                break;

            default:
                cout << "\nInvalid choice! Enter a number from 1 to 5." << endl;
        }

    } while (choice != 5);

    return 0;
}
