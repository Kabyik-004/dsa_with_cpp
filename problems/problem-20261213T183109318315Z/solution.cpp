#include <iostream>
#include <queue>
#include <vector>
#include <functional>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;

    for (int caseIndex = 0; caseIndex < T; ++caseIndex) {
        int n;
        int k;
        cin >> n >> k;

        priority_queue<int, vector<int>, greater<int>> smallestHeap;

        for (int i = 0; i < n; ++i) {
            int value;
            cin >> value;
            smallestHeap.push(value);
            if (smallestHeap.size() > static_cast<size_t>(k)) {
                smallestHeap.pop();
            }
        }

        long long answer = 0;
        while (!smallestHeap.empty()) {
            answer += smallestHeap.top();
            smallestHeap.pop();
        }

        cout << answer << '\n';
    }

    return 0;
}
