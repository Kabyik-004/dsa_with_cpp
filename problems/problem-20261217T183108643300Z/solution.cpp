#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int testCases;
    cin >> testCases;

    for (int tc = 0; tc < testCases; ++tc) {
        int n, k;
        cin >> n >> k;

        vector<int> prefix(n + 1, 0);
        for (int i = 1; i <= n; ++i) {
            int value;
            cin >> value;
            prefix[i] = prefix[i - 1] ^ value;
        }

        int answer = 0;
        for (int bit = 29; bit >= 0; --bit) {
            int candidate = answer | (1 << bit);
            vector<vector<unsigned char> > possible(k + 1,
                                                   vector<unsigned char>(n + 1, 0));
            possible[0][0] = 1;

            for (int groups = 1; groups <= k; ++groups) {
                for (int end = groups; end <= n; ++end) {
                    for (int start = groups - 1; start < end; ++start) {
                        if (possible[groups - 1][start] == 0) {
                            continue;
                        }

                        int segmentXor = prefix[end] ^ prefix[start];
                        if ((segmentXor & candidate) == candidate) {
                            possible[groups][end] = 1;
                            break;
                        }
                    }
                }
            }

            if (possible[k][n] == 1) {
                answer = candidate;
            }
        }

        cout << answer << '\n';
    }

    return 0;
}
