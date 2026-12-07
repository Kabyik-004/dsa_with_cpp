#include <iostream>
#include <vector>
using namespace std;

bool check(const vector<int>& values, int left, int right, int removed) {
    if (left >= right) {
        return true;
    }
    if (values[left] == values[right]) {
        return check(values, left + 1, right - 1, removed);
    }
    if (removed == 1) {
        return false;
    }
    return check(values, left + 1, right, 1) ||
           check(values, left, right - 1, 1);
}

int main() {
    int testCases;
    cin >> testCases;
    for (int test = 0; test < testCases; test++) {
        int n;
        cin >> n;
        vector<int> values(n);
        for (int i = 0; i < n; i++) {
            cin >> values[i];
        }
        cout << (check(values, 0, n - 1, 0) ? "YES" : "NO") << '\n';
    }
    return 0;
}
