// Only propose multipliers. Python checks the resulting inequalities independently.
#include "simplex.hpp"

int main() {
    int t;
    while (cin >> n >> r) {
        vector<int> columns;
        while (cin >> t && t >= 0) columns.push_back(t);
        vector<Row> a(2*n);
        for (int j = 0; j < n; ++j)
            for (int y : columns) {
                int bit = (y >> j) & 1, g = y >> n;
                a[2*j].push_back(bit-g);
                a[2*j+1].push_back(1-bit-g);
            }
        int height, literal;
        while (cin >> t && t >= 0) {
            cin >> height >> literal;
            Row row;
            for (int y : columns) {
                int u = literal == 2*n ? y >> n :
                    (((y >> (literal % n)) & 1) ^ (literal >= n));
                row.push_back(height*u + PC(y&t) - (r-1-(PC(t)<r)));
            }
            a.push_back(row);
        }
        vector<char> strict(a.size(), true);
        fill(strict.begin(), strict.begin()+2*n, false);
        vector<double> weights;
        Cert cert;
        if (point(a, strict, columns.size(), weights, cert)) {
            cout << "open";
        } else {
            cout << "cert";
            for (auto [i,u] : cert.y) {
                assert(u > 0 && u <= (Z)4e18);
                cout << " " << i << " " << (long long)u;
            }
        }
        cout << endl;
    }
}
