#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;

    for (int caseIndex = 0; caseIndex < t; ++caseIndex) {
        int n;
        int k;
        cin >> n >> k;

        vector<int> values(n);
        for (int i = 0; i < n; ++i) {
            cin >> values[i];
        }

        long long currentSum = 0;
        for (int i = 0; i < k; ++i) {
            currentSum += values[i];
        }

        long long answer = currentSum;
        for (int i = k; i < n; ++i) {
            currentSum += values[i];
            currentSum -= values[i - k];
            if (currentSum > answer) {
                answer = currentSum;
            }
        }

        cout << answer << '\n';
    }

    return 0;
}
