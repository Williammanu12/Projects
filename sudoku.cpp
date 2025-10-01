#include "sudoku.h"
#include <iostream>
#include <fstream>
#include <string>
#include <sstream>
using namespace std;

Sudoku::Sudoku(const char* filename) {
    ifstream file(filename);
    string line, num;
    int index = 0;

    while (getline(file, line)) {
        stringstream stream(line);
        while (getline(stream, num, ',')) {
            puzzle[index++] = stoi(num);
        }
    }

    file.close();
}

Sudoku::~Sudoku() {}

bool Sudoku::checkSudoku(int idx, int value) {
    int r = idx / 9;
    int c = idx % 9;

    for (int i = 0; i < 9; i++) {
        if (puzzle[r * 9 + i] == value) return false;
        if (puzzle[i * 9 + c] == value) return false;
    }

    int startRow = (r / 3) * 3;
    int startCol = (c / 3) * 3;

    for (int dr = 0; dr < 3; dr++) {
        for (int dc = 0; dc < 3; dc++) {
            if (puzzle[(startRow + dr) * 9 + (startCol + dc)] == value)
                return false;
        }
    }

    return true;
}

bool Sudoku::solveSudoku(int idx) {
    while (idx < 81 && puzzle[idx] != 0) idx++;

    if (idx == 81)
        return true;

    for (int num = 1; num <= 9; num++) {
        if (checkSudoku(idx, num)) {
            puzzle[idx] = num;
            if (solveSudoku(idx + 1)) return true;
            puzzle[idx] = 0;
        }
    }

    return false;
}

void Sudoku::solve() {
    solveSudoku(0);
}

void Sudoku::print() {
    for (int r = 0; r < 9; r++) {
        int base = r * 9;
        cout << puzzle[base];
        for (int c = 1; c < 9; c++) {
            cout << ',' << puzzle[base + c];
        }
        cout << endl;
    }
}
