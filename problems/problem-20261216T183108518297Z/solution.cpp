#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;

    for (int tc = 0; tc < T; ++tc) {
        int n;
        cin >> n;

        vector<long long> dp(n + 1, 0);
        dp[0] = 1;
        if (n >= 1) {
            dp[1] = 1;
        }

        for (int i = 2; i <= n; ++i) {
            dp[i] = dp[i - 1] + dp[i - 2];
        }

        cout << dp[n] << '\n';
    }

    return 0;
}
