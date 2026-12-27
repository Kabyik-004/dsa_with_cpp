#include <iostream>
#include <vector>
using namespace std;

int find(const vector<int>& arr, int target, int index) {
    if (index == (int)arr.size()) {
        return -1;
    }
    if (arr[index] == target) {
        return index;
    }
    return find(arr, target, index + 1);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;

    for (int tc = 0; tc < T; ++tc) {
        int n, target;
        cin >> n >> target;

        vector<int> arr(n);
        for (int i = 0; i < n; ++i) {
            cin >> arr[i];
        }

        cout << find(arr, target, 0);
        if (tc + 1 < T) {
            cout << '\n';
        }
    }

    return 0;
}
