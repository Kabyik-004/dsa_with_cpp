#include <iostream>
#include <queue>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;

    for (int tc = 0; tc < T; ++tc) {
        int n;
        long long k;
        cin >> n >> k;

        queue<int> packets;
        for (int i = 0; i < n; ++i) {
            int value;
            cin >> value;
            packets.push(value);
        }

        k %= n;
        for (long long i = 0; i < k; ++i) {
            int front = packets.front();
            packets.pop();
            packets.push(front);
        }

        for (int i = 0; i < n; ++i) {
            if (i > 0) {
                cout << ' ';
            }
            cout << packets.front();
            packets.pop();
        }
        cout << '\n';
    }

    return 0;
}
