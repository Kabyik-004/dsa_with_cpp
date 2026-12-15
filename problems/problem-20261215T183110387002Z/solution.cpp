#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

struct Task {
    long long reward;
    int deadline;
};

int findFree(vector<int>& parent, int slot) {
    if (parent[slot] == slot) {
        return slot;
    }
    parent[slot] = findFree(parent, parent[slot]);
    return parent[slot];
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int testCases;
    cin >> testCases;

    for (int tc = 0; tc < testCases; ++tc) {
        int n;
        cin >> n;

        vector<Task> tasks(n);
        for (int i = 0; i < n; ++i) {
            cin >> tasks[i].reward;
        }
        for (int i = 0; i < n; ++i) {
            cin >> tasks[i].deadline;
        }

        sort(tasks.begin(), tasks.end(), [](const Task& a, const Task& b) {
            return a.reward > b.reward;
        });

        vector<int> parent(n + 1);
        for (int i = 0; i <= n; ++i) {
            parent[i] = i;
        }

        long long answer = 0;
        for (int i = 0; i < n; ++i) {
            int slot = findFree(parent, tasks[i].deadline);
            if (slot > 0) {
                answer += tasks[i].reward;
                parent[slot] = findFree(parent, slot - 1);
            }
        }

        cout << answer << '\n';
    }

    return 0;
}
