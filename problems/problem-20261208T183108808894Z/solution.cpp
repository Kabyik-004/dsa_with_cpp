#include <iostream>

struct Node {
    int value;
    Node* next;

    Node(int v) : value(v), next(nullptr) {}
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int testCases;
    std::cin >> testCases;

    for (int tc = 0; tc < testCases; ++tc) {
        int n;
        std::cin >> n;

        Node* head = nullptr;
        Node* tail = nullptr;
        for (int i = 0; i < n; ++i) {
            int value;
            std::cin >> value;

            Node* node = new Node(value);
            if (head == nullptr) {
                head = node;
                tail = node;
            } else {
                tail->next = node;
                tail = node;
            }
        }

        Node* slow = head;
        Node* fast = head;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
        }

        std::cout << slow->value << '\n';

        Node* current = head;
        while (current != nullptr) {
            Node* next = current->next;
            delete current;
            current = next;
        }
    }

    return 0;
}
