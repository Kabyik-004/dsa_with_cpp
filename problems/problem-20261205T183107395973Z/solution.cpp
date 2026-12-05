#include <iostream>
using namespace std;

int main() {
    int T;
    cin >> T;

    for (int tc = 0; tc < T; ++tc) {
        int N, K;
        cin >> N >> K;

        int sum = 0;
        int answer = -1;
        for (int i = 1; i <= N; ++i) {
            int value;
            cin >> value;
            sum += value;
            if (answer == -1 && sum >= K) {
                answer = i;
            }
        }

        cout << answer << '\n';
    }

    return 0;
}
