#include <iostream>
using namespace std;

struct Node {
    int value;
    Node *left;
    Node *right;

    Node(int v) : value(v), left(nullptr), right(nullptr) {}
};

Node* insertNode(Node* root, int value) {
    if (root == nullptr) {
        return new Node(value);
    }
    if (value < root->value) {
        root->left = insertNode(root->left, value);
    } else if (value > root->value) {
        root->right = insertNode(root->right, value);
    }
    return root;
}

void inorder(Node* root, int values[], int& length) {
    if (root == nullptr) {
        return;
    }
    inorder(root->left, values, length);
    values[length] = root->value;
    length++;
    inorder(root->right, values, length);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;

    for (int tc = 0; tc < T; tc++) {
        int N;
        int target;
        cin >> N >> target;

        Node* root = nullptr;
        for (int i = 0; i < N; i++) {
            int value;
            cin >> value;
            root = insertNode(root, value);
        }

        int values[8];
        int length = 0;
        inorder(root, values, length);

        int left = 0;
        int right = length - 1;
        int pairs = 0;
        while (left < right) {
            int sum = values[left] + values[right];
            if (sum == target) {
                pairs++;
                left++;
                right--;
            } else if (sum < target) {
                left++;
            } else {
                right--;
            }
        }

        cout << pairs << '\n';
    }
    return 0;
}
