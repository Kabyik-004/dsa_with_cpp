#include <iostream>
#include <vector>
using namespace std;

int findRoot(vector<int>& parent, int station) {
    if (parent[station] == station) {
        return station;
    }
    parent[station] = findRoot(parent, parent[station]);
    return parent[station];
}

void joinStations(vector<int>& parent, vector<int>& size, int a, int b) {
    int rootA = findRoot(parent, a);
    int rootB = findRoot(parent, b);
    if (rootA == rootB) {
        return;
    }
    if (size[rootA] < size[rootB]) {
        int temp = rootA;
        rootA = rootB;
        rootB = temp;
    }
    parent[rootB] = rootA;
    size[rootA] = size[rootA] + size[rootB];
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);

    int testCount;
    cin >> testCount;

    for (int test = 0; test < testCount; ++test) {
        int n;
        int m;
        cin >> n >> m;

        vector<int> parent(n + 1);
        vector<int> size(n + 1, 1);
        for (int i = 1; i <= n; ++i) {
            parent[i] = i;
        }

        for (int link = 0; link < m; ++link) {
            int a;
            int b;
            cin >> a >> b;
            joinStations(parent, size, a, b);
        }

        int groups = 0;
        for (int i = 1; i <= n; ++i) {
            if (findRoot(parent, i) == i) {
                ++groups;
            }
        }
        cout << groups << '\n';
    }

    return 0;
}
