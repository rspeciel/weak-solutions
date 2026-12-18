// Joint upper bounds for all nonempty subsets of a four-by-four lattice.
// No floating point. Use a C++17 compiler with signed __int128 support.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <vector>

using I = long long;
using Wide = __int128;
constexpr I P = 65536, a = 40, R = 32;
struct Complex { I x, y; };
struct Pattern { int mask, sites, total; };

int site(int x, int y) {
    return ((x % 4 + 4) % 4) + 4 * ((y % 4 + 4) % 4);
}
std::vector<Pattern> representatives() {
    std::vector<Pattern> reps;
    for (int mask = 1; mask < 65536; ++mask) {
        bool keep = true;
        for (int t = 0; t < 16 && keep; ++t)
            for (int s = 0; s < 8 && keep; ++s) {
                int image = 0;
                for (int c = 0; c < 16; ++c) if ((mask >> c) & 1) {
                    int x = c % 4, y = c / 4;
                    if (s & 1) std::swap(x, y);
                    if (s & 2) x = -x;
                    if (s & 4) y = -y;
                    image |= 1 << site(x + t % 4, y + t / 4);
                }
                if (image < mask) keep = false;
            }
        if (keep) reps.push_back({mask, __builtin_popcount(mask), 0});
    }
    return reps;
}

// Lower bound by rounded Schur elimination. All quotients in this
// function truncate toward zero. Stop at a zero pivot or before any
// outsize update. Previously counted negative pivots remain valid.
int inertia(const Complex H[16], int mask) {
    int sites[16], k = 0;
    for (int i = 0; i < 16; ++i) if ((mask >> i) & 1) sites[k++] = i;
    Complex T[16][16];
    for (int i = 0; i < k; ++i) for (int j = i; j < k; ++j) {
        const int b = sites[i], c = sites[j];
        T[i][j] = H[site(b % 4 - c % 4, b / 4 - c / 4)];
    }
    int n = 0;
    for (int i = 0; i < k; ++i) {
        I d = T[i][i].x;
        if (!d) return n;
        n += (d < 0);
        for (int j = i + 1; j < k; ++j) {
            Complex l = T[i][j];
            if (std::abs(l.x) > 2000000000 || std::abs(l.y) > 2000000000)
                return n;
        }
        for (int j = i + 1; j < k; ++j) {
            Complex l = T[i][j];
            T[j][j].x += 2 * (k - i - 1);
            for (int u = j; u < k; ++u) {
                Complex r = T[i][u];
                I f = (l.x * r.x + l.y * r.y) / d;
                I h = (l.x * r.y - l.y * r.x) / d;
                if (std::abs(f) > 10000000000LL || std::abs(h) > 10000000000LL)
                    return n;
                T[j][u].x -= f;
                T[j][u].y -= h;
            }
        }
    }
    return n;
}

// On a twist square bound the sum for each residue class. For a class
// containing unresolved poles, the entire class can cost at most one.
int majorant(int g, int i, int j, Complex H[16]) {
    const I e = I(g) * g, lo = 65 * e - e / 128, hi = 65 * e + e / 128;
    const I limit = R * R * e;
    I w[16];
    bool pole[16] = {};
    for (auto& z: w) z = 1 + P * a * a * e / (16 * (limit - hi));
    for (int x = -R; x < R; ++x) for (int y = -R; y < R; ++y) {
        int r = site(x, y);
        I b = std::min(std::abs(x * g + i), std::abs(x * g + i + 1));
        I c = std::min(std::abs(y * g + j), std::abs(y * g + j + 1));
        I d = b * b + c * c, D = d + 2 * (b + c) + 2;
        if (d >= limit) continue;
        I L = std::max<I>(0, 300 * a * a * e - 987 * D);
        if (D < lo) {
            w[r] -= P * L / (300 * a * a * (hi - d));
        } else if (d > hi) {
            w[r] += 1 + I(Wide(P) * e * (100 * a * a * e) /
                            (Wide(100 * a * a * e + 328 * d) * (d - hi)));
        } else pole[r] = true;
        // Subtract a lower bound for the mass already treated.
        w[r] -= P * L / (300 * a * a * (limit - hi));
    }
    int poles = 0;
    for (int r = 0; r < 16; ++r) {
        poles += pole[r];
        for (int c = 0; c < 16; ++c) {
            switch (((c % 4) * (r % 4) + (c / 4) * (r / 4)) % 4) {
                case 0: H[c].x += w[r]; break;
                case 1: H[c].y += w[r]; break;
                case 2: H[c].x -= w[r]; break;
                case 3: H[c].y -= w[r]; break;
            }
        }
    }
    return poles;
}

void check(const std::vector<Pattern>& all, int g, int first, int last) {
    std::vector<Pattern> reps;
    for (auto p: all) if (p.sites >= first && p.sites <= last) reps.push_back(p);
    if (g % 16 || g > 1024) std::abort();
    // Simultaneous twist reflection maps this half of the torus onto the other.
    for (int i = 0; i < g; ++i) for (int j = 0; j < g / 2; ++j) {
        Complex H[16] = {};
        int poles = majorant(g, i, j, H);
        for (auto& p: reps)
            p.total += 2 * std::max(0, inertia(H, p.mask) - poles);
    }
    for (int k = first; k <= last; ++k) {
        int lowest = 1000000000, mask = 0;
        for (auto p: reps) if (p.sites == k && p.total < lowest) {
            lowest = p.total;
            mask = p.mask;
        }
        std::cout << k << " " << g << " " << lowest << " " << mask << std::endl;
        if (!mask || 100LL * lowest <= 23LL * g * g * k) std::abort();
    }
}

int main() {
    auto all = representatives();
    if (all.size() != 804) std::abort();
    std::cout << "sites grid min_total attaining_mask" << std::endl;
    check(all, 1024, 1, 1); check(all, 768, 2, 4);
    check(all, 384, 5, 6);
    check(all, 256, 7, 16);
    std::cout << "PASS" << std::endl;
}
