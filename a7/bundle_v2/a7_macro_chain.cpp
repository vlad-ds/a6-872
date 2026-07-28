#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <unordered_map>
#include <vector>

namespace {

constexpr int N = 7;
constexpr int MAX_GAP = N - 2;          // g = 0,...,5
constexpr int GAP_COUNT = MAX_GAP + 1;
constexpr int ROTATION_CLASSES = 720;   // (N-1)!
constexpr int MASK_WORDS = (ROTATION_CLASSES + 63) / 64;
constexpr int SUCCESSORS = 6;           // 3! solutions to I(z') = O(T_g(z))

using Perm = std::array<int, N>;
using Mask = std::array<std::uint64_t, MASK_WORDS>;

std::uint32_t encode(const Perm& p) {
    std::uint32_t x = 0;
    for (int a : p) x = (x << 3U) | static_cast<std::uint32_t>(a);
    return x;
}

Perm rotate_full(const Perm& p, int k) {
    Perm q{};
    for (int i = 0; i < N; ++i) q[i] = p[(i + k) % N];
    return q;
}

std::uint32_t rotation_class_key(const Perm& p) {
    std::uint32_t best = std::numeric_limits<std::uint32_t>::max();
    for (int k = 0; k < N; ++k) best = std::min(best, encode(rotate_full(p, k)));
    return best;
}

// P = S^{-1}: fix the first symbol and rotate the last N-1 symbols right.
Perm P_map(const Perm& z) {
    Perm p{};
    p[0] = z[0];
    p[1] = z[N - 1];
    for (int i = 2; i < N; ++i) p[i] = z[i - 1];
    return p;
}

Perm P_power(Perm z, int g) {
    for (int i = 0; i < g; ++i) z = P_map(z);
    return z;
}

Perm shift_left(const Perm& z) {
    Perm p{};
    for (int i = 0; i < N - 1; ++i) p[i] = z[i + 1];
    p[N - 1] = z[0];
    return p;
}

int popcount(const Mask& m) {
    int total = 0;
    for (std::uint64_t word : m) total += __builtin_popcountll(word);
    return total;
}

struct MacroSystem {
    std::vector<Perm> permutations;
    std::unordered_map<std::uint32_t, int> permutation_index;
    std::unordered_map<std::uint32_t, int> class_index;
    std::vector<std::array<Mask, GAP_COUNT>> support;
    std::vector<std::array<std::array<int, SUCCESSORS>, GAP_COUNT>> successors;

    MacroSystem() {
        Perm p{};
        std::iota(p.begin(), p.end(), 0);
        do {
            const int id = static_cast<int>(permutations.size());
            permutations.push_back(p);
            permutation_index.emplace(encode(p), id);
        } while (std::next_permutation(p.begin(), p.end()));

        for (const Perm& z : permutations) {
            const std::uint32_t key = rotation_class_key(z);
            if (class_index.find(key) == class_index.end()) {
                const int id = static_cast<int>(class_index.size());
                class_index.emplace(key, id);
            }
        }

        if (permutations.size() != 5040 || class_index.size() != ROTATION_CLASSES) {
            throw std::runtime_error("bad permutation or rotation-class census");
        }

        support.resize(permutations.size());
        successors.resize(permutations.size());

        for (int zi = 0; zi < static_cast<int>(permutations.size()); ++zi) {
            const Perm& z = permutations[zi];

            // Lambda(z) = genLoop(shift(z)). Its marker is z[0], and its
            // remaining N-1 symbols occur in the cyclic order z[1],...,z[N-1].
            const Perm shifted = shift_left(z);
            const int marker = shifted[N - 1];
            std::array<int, N - 1> prefix{};
            for (int i = 0; i < N - 1; ++i) prefix[i] = shifted[i];

            std::array<int, N - 1> incidences{};
            for (int k = 0; k < N - 1; ++k) {
                Perm generator{};
                for (int i = 0; i < N - 1; ++i) {
                    generator[i] = prefix[(i + k) % (N - 1)];
                }
                generator[N - 1] = marker;
                incidences[k] = class_index.at(rotation_class_key(generator));
            }
            std::sort(incidences.begin(), incidences.end());
            if (std::adjacent_find(incidences.begin(), incidences.end()) != incidences.end()) {
                throw std::runtime_error("a loop met a rotation class more than once");
            }

            for (int g = 0; g <= MAX_GAP; ++g) {
                Mask mask{};
                for (int c : incidences) mask[c >> 6] |= (1ULL << (c & 63));

                // Mask_g(z) = {rotClass(P^i z): 0 <= i < g}.
                for (int i = 0; i < g; ++i) {
                    const int c = class_index.at(rotation_class_key(P_power(z, i)));
                    const std::uint64_t bit = 1ULL << (c & 63);
                    if ((mask[c >> 6] & bit) == 0) {
                        throw std::runtime_error("claimed omitted class is not incident");
                    }
                    mask[c >> 6] &= ~bit;
                }
                if (popcount(mask) != (N - 1 - g)) {
                    throw std::runtime_error("bad interval-macro support size");
                }
                support[zi][g] = mask;

                // Enumerate all z' satisfying I(z') = O(P^g z). Four symbols
                // are fixed; the remaining three occupy positions 0,1,6.
                const Perm transferred = P_power(z, g);
                std::array<bool, N> fixed_symbol{};
                for (int i = 3; i < N; ++i) fixed_symbol[transferred[i]] = true;

                std::array<int, 3> remaining{};
                int r = 0;
                for (int a = 0; a < N; ++a) {
                    if (!fixed_symbol[a]) remaining[r++] = a;
                }
                if (r != 3) throw std::runtime_error("bad port complement");

                std::sort(remaining.begin(), remaining.end());
                int k = 0;
                do {
                    Perm next{};
                    next[0] = remaining[0];
                    next[1] = remaining[1];
                    for (int i = 3; i < N; ++i) next[i - 1] = transferred[i];
                    next[N - 1] = remaining[2];
                    successors[zi][g][k++] = permutation_index.at(encode(next));
                } while (std::next_permutation(remaining.begin(), remaining.end()));
                if (k != SUCCESSORS) throw std::runtime_error("bad successor census");
            }
        }
    }
};

struct ExactSearch {
    MacroSystem& system;
    int budget;
    Mask used{};
    std::uint64_t nodes = 0;
    int best = 0;
    std::vector<int> gaps;
    std::vector<int> best_gaps;

    ExactSearch(MacroSystem& s, int g) : system(s), budget(g) {}

    bool disjoint(const Mask& candidate) const {
        for (int i = 0; i < MASK_WORDS; ++i) {
            if ((candidate[i] & used[i]) != 0) return false;
        }
        return true;
    }

    void toggle(const Mask& candidate) {
        for (int i = 0; i < MASK_WORDS; ++i) used[i] ^= candidate[i];
    }

    void dfs(int z, int spent, int length) {
        ++nodes;
        if (length > best) {
            best = length;
            best_gaps = gaps;
        }

        for (int g = 0; g <= MAX_GAP && spent + g <= budget; ++g) {
            const Mask& candidate = system.support[z][g];
            if (!disjoint(candidate)) continue;

            toggle(candidate);
            gaps.push_back(g);
            for (int k = 0; k < SUCCESSORS; ++k) {
                dfs(system.successors[z][g][k], spent + g, length + 1);
            }
            gaps.pop_back();
            toggle(candidate);
        }
    }

    void run() {
        const auto start = std::chrono::steady_clock::now();
        // Relabelling symbols sends any initial break state to 0123456, so one
        // normalized root represents every possible root.
        dfs(/*z=*/0, /*spent=*/0, /*length=*/0);
        const double seconds = std::chrono::duration<double>(
            std::chrono::steady_clock::now() - start).count();

        std::cout << "G=" << budget << " M=" << best << " nodes=" << nodes
                  << " sec=" << seconds << " gaps=";
        for (int g : best_gaps) std::cout << g << ',';
        std::cout << '\n';
    }
};

}  // namespace

int main(int argc, char** argv) {
    try {
        int lo = 0;
        int hi = 12;
        if (argc > 1) lo = hi = std::stoi(argv[1]);
        if (argc > 2) hi = std::stoi(argv[2]);
        if (lo < 0 || hi < lo) throw std::runtime_error("invalid budget range");

        MacroSystem system;
        for (int g = lo; g <= hi; ++g) {
            ExactSearch search(system, g);
            search.run();
        }
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "error: " << e.what() << '\n';
        return 1;
    }
}
