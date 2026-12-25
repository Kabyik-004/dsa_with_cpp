#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;

    for (int tc = 0; tc < t; ++tc) {
        int n, k;
        cin >> n >> k;

        vector<int> a(n);
        for (int i = 0; i < n; ++i) {
            cin >> a[i];
        }

        unordered_map<int, int> count;
        int left = 0;
        int best = 0;

        for (int right = 0; right < n; ++right) {
            ++count[a[right]];

            while (static_cast<int>(count.size()) > k) {
                --count[a[left]];
                if (count[a[left]] == 0) {
                    count.erase(a[left]);
                }
                ++left;
            }

            int length = right - left + 1;
            if (length > best) {
                best = length;
            }
        }

        cout << best << '\n';
    }

    return 0;
}
