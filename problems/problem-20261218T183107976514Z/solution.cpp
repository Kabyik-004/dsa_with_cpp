#include <iostream>
#include <unordered_map>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int testCount;
    cin >> testCount;

    for (int testIndex = 0; testIndex < testCount; ++testIndex) {
        int n, k;
        cin >> n >> k;

        int* values = new int[n];
        for (int i = 0; i < n; ++i) {
            cin >> values[i];
        }

        unordered_map<int, int> frequency;
        int left = 0;
        int answer = 0;

        for (int right = 0; right < n; ++right) {
            ++frequency[values[right]];

            while (static_cast<int>(frequency.size()) > k) {
                --frequency[values[left]];
                if (frequency[values[left]] == 0) {
                    frequency.erase(values[left]);
                }
                ++left;
            }

            int windowLength = right - left + 1;
            if (windowLength > answer) {
                answer = windowLength;
            }
        }

        cout << answer << '\n';
        delete[] values;
    }

    return 0;
}
