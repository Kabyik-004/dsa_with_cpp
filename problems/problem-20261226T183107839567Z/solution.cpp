#include <iostream>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;

    for (int test = 0; test < t; ++test) {
        int n;
        cin >> n;

        long long values[8];
        for (int i = 0; i < n; ++i) {
            cin >> values[i];
        }

        long long threshold;
        cin >> threshold;

        int answer = -1;
        long long prefixSum = 0;
        for (int i = 0; i < n; ++i) {
            prefixSum += values[i];
            if (prefixSum >= threshold) {
                answer = i + 1;
                break;
            }
        }

        cout << answer << '\n';
    }

    return 0;
}
