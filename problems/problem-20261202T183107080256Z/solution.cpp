#include <iostream>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;

    for (int caseIndex = 0; caseIndex < t; ++caseIndex) {
        int n;
        cin >> n;

        int scores[8];
        for (int i = 0; i < n; ++i) {
            cin >> scores[i];
        }

        int target;
        cin >> target;

        int left = 0;
        int right = n - 1;
        int answer = -1;

        while (left <= right) {
            int middle = left + (right - left) / 2;
            if (scores[middle] >= target) {
                answer = middle;
                right = middle - 1;
            } else {
                left = middle + 1;
            }
        }

        cout << answer << '\n';
    }

    return 0;
}
