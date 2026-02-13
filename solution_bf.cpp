#include <iostream>
#include <vector>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    long long t;
    cin >> n >> t;

    vector<long long> p(n), f(n);
    for (int i = 0; i < n; i++) {
        cin >> p[i];
    }
    for (int i = 0; i < n; i++) {
        cin >> f[i];
    }

    long long credits = t;
    long long shardsBought = 0;
    int i = 0; // 0-based index, starts at bay 1

    while (true) {
        // Step 1: buy exactly one shard if possible
        if (credits >= p[i]) {
            credits -= p[i];
            shardsBought++;
        }

        // Step 2/3: move if possible, else end expedition
        if (credits >= f[i]) {
            credits -= f[i];
            i++;
            if (i == n) {
                i = 0;
            }
        } else {
            break;
        }
    }

    cout << shardsBought << "\n";
    return 0;
}