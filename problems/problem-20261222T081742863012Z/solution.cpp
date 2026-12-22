#include <iostream>
#include <unordered_set>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;

    for (int test = 0; test < T; ++test) {
        int N;
        cin >> N;

        unordered_set<int> seen;
        int answer = -1;

        for (int i = 0; i < N; ++i) {
            int value;
            cin >> value;
            if (answer == -1) {
                if (seen.find(value) != seen.end()) {
                    answer = value;
                } else {
                    seen.insert(value);
                }
            }
        }

        cout << answer << '\n';
    }

    return 0;
}
