#include <iostream>
#include <unordered_map>
#include <algorithm>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;

    for (int tc = 0; tc < T; ++tc) {
        int N, K;
        cin >> N >> K;

        int A[100];
        for (int i = 0; i < N; ++i) {
            cin >> A[i];
        }

        unordered_map<int, int> count;
        int left = 0;
        int best = N + 1;

        for (int right = 0; right < N; ++right) {
            ++count[A[right]];

            while (count.size() >= static_cast<size_t>(K)) {
                best = min(best, right - left + 1);
                --count[A[left]];
                if (count[A[left]] == 0) {
                    count.erase(A[left]);
                }
                ++left;
            }
        }

        if (best == N + 1) {
            cout << 0 << '\n';
        } else {
            cout << best << '\n';
        }
    }

    return 0;
}
