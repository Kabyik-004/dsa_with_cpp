#include <iostream>
#include <vector>

int main() {
    int cases;
    std::cin >> cases;
    while (cases--) {
        int n, k;
        std::cin >> n >> k;
        std::vector<int> labels(n);
        int suffix = 0;
        int answer = 0;
        for (int i = 0; i < n; ++i) {
            std::cin >> labels[i];
            if (i == 0 || labels[i] % 2 == labels[i - 1] % 2) {
                suffix = 1;
            } else {
                ++suffix;
            }
            if (suffix >= k && labels[i] == labels[i - k + 1]) {
                ++answer;
            }
        }
        std::cout << answer << '\n';
    }
}
