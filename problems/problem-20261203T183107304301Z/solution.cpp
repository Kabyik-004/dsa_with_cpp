#include <iostream>
#include <algorithm>
#include <cstdlib>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;

    for (int tc = 0; tc < T; ++tc) {
        int n;
        long long target;
        cin >> n >> target;

        long long a[8];
        for (int i = 0; i < n; ++i) {
            cin >> a[i];
        }

        int bestI = 0;
        int bestJ = n - 1;
        long long bestSum = a[0] + a[n - 1];
        long long bestDistance = llabs(bestSum - target);

        int i = 0;
        int j = n - 1;
        while (i < j) {
            long long sum = a[i] + a[j];
            long long distance = llabs(sum - target);

            if (distance < bestDistance ||
                (distance == bestDistance &&
                 (i < bestI || (i == bestI && j < bestJ)))) {
                bestDistance = distance;
                bestI = i;
                bestJ = j;
                bestSum = sum;
            }

            if (sum < target) {
                ++i;
            } else if (sum > target) {
                --j;
            } else {
                --j;
            }
        }

        cout << bestI + 1 << ' ' << bestJ + 1 << ' ' << bestSum << '\n';
    }

    return 0;
}
