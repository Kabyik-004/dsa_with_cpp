#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int testCases;
    cin >> testCases;

    for (int tc = 0; tc < testCases; ++tc) {
        int n;
        cin >> n;

        vector<int> values(n);
        for (int i = 0; i < n; ++i) {
            cin >> values[i];
        }

        int deepest = -1;
        int answer = 0;

        for (int i = 0; i < n; ++i) {
            if (values[i] == -1) {
                continue;
            }

            int depth = 0;
            int position = i + 1;
            while (position > 1) {
                position /= 2;
                ++depth;
            }

            if (depth > deepest) {
                deepest = depth;
                answer = values[i];
            } else if (depth == deepest) {
                answer += values[i];
            }
        }

        cout << answer << '\n';
    }

    return 0;
}
