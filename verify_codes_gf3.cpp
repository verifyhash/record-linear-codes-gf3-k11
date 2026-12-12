// Standalone zero-dependency C++20 exhaustive direct u*G odometer verifier for Release 126:
// Verifies [243, 11, 153]_3 (parent base) and four NEW LIVE codetables.de records:
//   [223, 11, 135]_3, [211, 11, 126]_3, [197, 11, 116]_3, [187, 11, 109]_3
// by directly multiplying ALL 88,573 projective (= 177,146 nonzero) messages u in GF(3)^11
// against the explicit generator matrices loaded from codes/*_G.txt (zero shortcuts).
// Compile & run: g++ -O3 -std=c++20 verify_codes_gf3.cpp -o verify_codes_gf3 && ./verify_codes_gf3
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

struct Target {
    const char* path;
    int n;
    int expected_d;
    uint64_t expected_Ad_nonzero;
};

struct Vec3 {
    // One-hot 2-bit-sliced representation of up to 256 GF(3) entries across 4 uint64_t words:
    //   0 -> (0, 0), 1 -> (1, 0), 2 -> (0, 1)
    uint64_t b0[4]{0, 0, 0, 0};
    uint64_t b1[4]{0, 0, 0, 0};
};

static inline Vec3 add_mod3(const Vec3& a, const Vec3& b, const uint64_t mask[4]) {
    Vec3 out;
    for (int w = 0; w < 4; ++w) {
        uint64_t az = mask[w] ^ (a.b0[w] | a.b1[w]);
        uint64_t bz = mask[w] ^ (b.b0[w] | b.b1[w]);
        out.b0[w] = (a.b0[w] & bz) | (az & b.b0[w]) | (a.b1[w] & b.b1[w]);
        out.b1[w] = (a.b1[w] & bz) | (az & b.b1[w]) | (a.b0[w] & b.b0[w]);
    }
    return out;
}

static inline int weight_vec3(const Vec3& v) {
    return __builtin_popcountll(v.b0[0] | v.b1[0])
         + __builtin_popcountll(v.b0[1] | v.b1[1])
         + __builtin_popcountll(v.b0[2] | v.b1[2])
         + __builtin_popcountll(v.b0[3] | v.b1[3]);
}

static std::vector<std::vector<uint8_t>> load_G(const char* path, int k, int n) {
    std::ifstream in(path);
    if (!in) throw std::runtime_error(std::string("Failed to open ") + path);
    std::vector<std::vector<uint8_t>> G(k, std::vector<uint8_t>(n, 0));
    std::string line;
    for (int r = 0; r < k; ++r) {
        if (!std::getline(in, line)) throw std::runtime_error("Unexpected EOF");
        std::istringstream iss(line);
        for (int c = 0; c < n; ++c) {
            int val = -1;
            if (!(iss >> val) || val < 0 || val > 2) throw std::runtime_error("Invalid GF(3) entry");
            G[r][c] = static_cast<uint8_t>(val);
        }
    }
    return G;
}

static void verify_one(const Target& T) {
    constexpr int K = 11;
    auto G = load_G(T.path, K, T.n);
    uint64_t mask[4]{0, 0, 0, 0};
    for (int c = 0; c < T.n; ++c) mask[c >> 6] |= (1ULL << (c & 63));

    std::array<std::array<Vec3, 3>, K> scaled{};
    for (int r = 0; r < K; ++r) {
        for (int a = 1; a <= 2; ++a) {
            Vec3 v{};
            for (int c = 0; c < T.n; ++c) {
                uint8_t prod = static_cast<uint8_t>((a * G[r][c]) % 3);
                int w = c >> 6, bit = c & 63;
                if (prod == 1) v.b0[w] |= (1ULL << bit);
                else if (prod == 2) v.b1[w] |= (1ULL << bit);
            }
            scaled[r][a] = v;
        }
    }

    int min_d = T.n + 1;
    uint64_t min_proj = 0;
    uint64_t checked_proj = 0;

    auto dfs = [&](auto&& self, int r, const Vec3& acc) -> void {
        if (r == K) {
            int wt = weight_vec3(acc);
            if (wt < min_d) { min_d = wt; min_proj = 1; }
            else if (wt == min_d) { ++min_proj; }
            ++checked_proj;
            return;
        }
        self(self, r + 1, acc);
        self(self, r + 1, add_mod3(acc, scaled[r][1], mask));
        self(self, r + 1, add_mod3(acc, scaled[r][2], mask));
    };

    for (int lead = 0; lead < K; ++lead) {
        dfs(dfs, lead + 1, scaled[lead][1]);
    }

    if (checked_proj != 88573ULL) throw std::runtime_error("Projective count mismatch");
    uint64_t Ad_nz = min_proj * 2ULL;
    std::cout << "[C++20 EXHAUSTIVE DIRECT u*G] [" << T.n << ", 11, " << min_d << "]_3: "
              << "checked " << (checked_proj * 2ULL) << " nonzero codewords, "
              << "A_" << min_d << " = " << Ad_nz << "\n";
    if (min_d != T.expected_d || Ad_nz != T.expected_Ad_nonzero) {
        throw std::runtime_error("Mismatch vs claimed (d, A_d)!");
    }
}

int main() {
    const Target targets[] = {
        {"codes/gf3_n243_k11_d153_parent_G.txt", 243, 153, 58806ULL},
        {"codes/gf3_n223_k11_d135_G.txt", 223, 135, 276ULL},
        {"codes/gf3_n211_k11_d126_G.txt", 211, 126, 222ULL},
        {"codes/gf3_n197_k11_d116_G.txt", 197, 116, 168ULL},
        {"codes/gf3_n187_k11_d109_G.txt", 187, 109, 132ULL}
    };
    for (const auto& t : targets) verify_one(t);
    std::cout << "[VERIFY PASS] All 5 GF(3) [n, 11, d]_3 codes independently verified over all 177,146 nonzero codewords.\n";
    return 0;
}
