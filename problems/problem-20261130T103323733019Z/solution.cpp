#include <iostream>
#include <string>
using namespace std;

bool isVowel(char c) {
    return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);

    int testCount;
    cin >> testCount;

    for (int test = 0; test < testCount; ++test) {
        string s;
        cin >> s;

        bool alternates = true;
        for (int i = 1; i < (int)s.size(); ++i) {
            if (isVowel(s[i]) == isVowel(s[i - 1])) {
                alternates = false;
                break;
            }
        }

        if (alternates) {
            cout << "YES\n";
        } else {
            cout << "NO\n";
        }
    }

    return 0;
}
