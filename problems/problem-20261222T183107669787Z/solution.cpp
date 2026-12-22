#include <iostream>
using namespace std;

struct Member {
    int id;
    int score;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int testCases;
    cin >> testCases;

    for (int test = 0; test < testCases; ++test) {
        int n;
        cin >> n;

        Member members[8];
        for (int i = 0; i < n; ++i) {
            cin >> members[i].id >> members[i].score;
        }

        int target;
        cin >> target;

        for (int i = 1; i < n; ++i) {
            Member current = members[i];
            int j = i - 1;
            while (j >= 0) {
                bool comesBefore =
                    current.score > members[j].score ||
                    (current.score == members[j].score &&
                     current.id < members[j].id);
                if (!comesBefore) {
                    break;
                }
                members[j + 1] = members[j];
                --j;
            }
            members[j + 1] = current;
        }

        int position = 1;
        for (int i = 0; i < n; ++i) {
            if (members[i].id == target) {
                position = i + 1;
                break;
            }
        }
        cout << position << '\n';
    }

    return 0;
}
