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
        long long limit;
        cin >> n >> limit;

        vector<long long> a(n);
        for (int i = 0; i < n; ++i) {
            cin >> a[i];
        }

        long long answer = 0;
        int left = 0;
        int right = n - 1;
        while (left < right) {
            if (a[left] + a[right] <= limit) {
                answer += right - left;
                ++left;
            } else {
                --right;
            }
        }

        cout << answer << '\n';
    }

    return 0;
}
