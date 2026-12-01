#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int testCases;
    cin >> testCases;

    for (int test = 0; test < testCases; ++test) {
        int n;
        cin >> n;

        vector<int> height(n);
        for (int i = 0; i < n; ++i) {
            cin >> height[i];
        }

        sort(height.begin(), height.end());

        int answer = 0;
        for (int i = 1; i < n; ++i) {
            answer += abs(height[i] - height[i - 1]);
        }

        cout << answer << '\n';
    }

    return 0;
}
