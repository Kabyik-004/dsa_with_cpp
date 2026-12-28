#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

int n;
vector<string> rows;
vector<vector<int> > memo;

bool canComplete(int pos, int previous) {
    if (pos == n) {
        return true;
    }
    if (memo[pos][previous] != -1) {
        return memo[pos][previous] == 1;
    }

    for (int i = 0; i < 26; ++i) {
        char choice = char('a' + i);
        if (rows[pos].find(choice) == string::npos) {
            continue;
        }
        if (i == previous) {
            continue;
        }
        if (canComplete(pos + 1, i)) {
            memo[pos][previous] = 1;
            return true;
        }
    }

    memo[pos][previous] = 0;
    return false;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;
    for (int tc = 0; tc < T; ++tc) {
        cin >> n;
        rows.assign(n, "");
        for (int i = 0; i < n; ++i) {
            cin >> rows[i];
        }

        memo.assign(n + 1, vector<int>(27, -1));
        if (!canComplete(0, 26)) {
            cout << "-1\n";
            continue;
        }

        string answer;
        int previous = 26;
        for (int pos = 0; pos < n; ++pos) {
            for (int i = 0; i < 26; ++i) {
                char choice = char('a' + i);
                if (rows[pos].find(choice) == string::npos) {
                    continue;
                }
                if (i == previous) {
                    continue;
                }
                if (canComplete(pos + 1, i)) {
                    answer.push_back(choice);
                    previous = i;
                    break;
                }
            }
        }
        cout << answer << '\n';
    }
    return 0;
}
