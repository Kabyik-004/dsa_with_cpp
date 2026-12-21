#include <iostream>
#include <string>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int t;
    std::cin >> t;

    for (int caseIndex = 0; caseIndex < t; ++caseIndex) {
        std::string s;
        std::cin >> s;

        bool seen[26] = {false};
        int answer = 0;

        for (int i = 0; i < (int)s.size(); ++i) {
            int index = s[i] - 'a';
            if (seen[index]) {
                break;
            }
            seen[index] = true;
            ++answer;
        }

        std::cout << answer << '\n';
    }

    return 0;
}
