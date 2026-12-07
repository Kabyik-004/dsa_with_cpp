#include <iostream>
using namespace std;

int n;
int k;
int used;
int answer;

void search(int position, int previous)
{
    if (position == n)
    {
        if (used == k)
        {
            answer++;
        }
        return;
    }

    search(position + 1, 0);

    if (previous == 0 && used < k)
    {
        used++;
        search(position + 1, 1);
        used--;
    }
}

int main()
{
    int t;
    cin >> t;

    for (int caseIndex = 0; caseIndex < t; caseIndex++)
    {
        cin >> n >> k;
        used = 0;
        answer = 0;
        search(0, 0);
        cout << answer << '\n';
    }

    return 0;
}
