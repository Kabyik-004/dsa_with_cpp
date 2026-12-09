#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);

    int T;
    cin >> T;
    for (int tc = 0; tc < T; ++tc) {
        int n;
        long long k;
        cin >> n >> k;

        vector<long long> stack;
        for (int i = 0; i < n; ++i) {
            long long weight;
            cin >> weight;
            stack.push_back(weight);

            while (stack.size() >= 2) {
                int last = (int)stack.size() - 1;
                long long sum = stack[last] + stack[last - 1];
                if (sum % k != 0) {
                    break;
                }
                stack.pop_back();
                stack.pop_back();
                stack.push_back(sum);
            }
        }

        long long answer = 0;
        for (int i = 0; i < (int)stack.size(); ++i) {
            answer += stack[i];
        }
        cout << answer << '\n';
    }
    return 0;
}
