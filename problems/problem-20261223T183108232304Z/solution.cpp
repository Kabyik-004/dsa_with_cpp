#include <iostream>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;

    for (int tc = 0; tc < T; ++tc) {
        int n, target;
        cin >> n >> target;

        int arr[8];
        for (int i = 0; i < n; ++i) {
            cin >> arr[i];
        }

        int left = 0;
        int right = n;
        while (left < right) {
            int middle = left + (right - left) / 2;
            if (arr[middle] >= target) {
                right = middle;
            } else {
                left = middle + 1;
            }
        }

        if (left < n && arr[left] == target) {
            cout << left << '\n';
        } else {
            cout << "-1\n";
        }
    }

    return 0;
}
