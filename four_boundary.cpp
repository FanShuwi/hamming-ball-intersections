#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

struct Test {
    int length, separation;
    std::uint32_t expected;
};

// Complementing a column preserves the optimization problem. Its first row
// can therefore be set to zero. Permuting columns leaves eight multiplicities.
class Enumeration {
    Test test;
    std::array<int, 8> counts{};
    std::uint32_t best = 0;
    long long all_profiles = 0, separated_profiles = 0, maximizing_profiles = 0;

    void count_outputs() {
        ++all_profiles;
        std::array<std::uint32_t, 4> centers{};
        int offset = 0;
        for (int type = 0; type < 8; ++type) {
            auto block = ((1u << counts[type]) - 1u) << offset;
            for (int j = 0; j < 3; ++j)
                if (type & (1 << j)) centers[j + 1] |= block;
            offset += counts[type];
        }
        for (int i = 0; i < 4; ++i)
            for (int j = 0; j < i; ++j)
                if (std::popcount(centers[i] ^ centers[j]) < test.separation) return;
        ++separated_profiles;
        const int radius = (3 * test.separation - test.length) / 2;
        std::uint32_t size = 0;
        for (std::uint32_t word = 0; word < (1u << test.length); ++word) {
            if (std::all_of(centers.begin(), centers.end(), [&](auto c) {
                    return std::popcount(c ^ word) <= radius;
                })) ++size;
        }
        if (size > best) {
            best = size;
            maximizing_profiles = 0;
        }
        if (size == best) ++maximizing_profiles;
    }

    void visit(int type, int left) {
        if (type == 7) {
            counts[type] = left;
            count_outputs();
            return;
        }
        for (int c = 0; c <= left; ++c) {
            counts[type] = c;
            visit(type + 1, left - c);
        }
    }

public:
    explicit Enumeration(Test input) : test(input) {}
    bool run() {
        visit(0, test.length);
        std::cout << test.length << " " << test.separation << " "
                  << all_profiles << " " << separated_profiles << " " << best
                  << " " << maximizing_profiles << "\n";
        return best == test.expected;
    }
};

int main() {
    std::cout << "n k profiles separated max ties\n";
    const std::vector<Test> tests = {
        {5, 3, 0}, {6, 4, 8}, {8, 4, 1}, {10, 6, 8},
        {12, 8, 216}, {14, 8, 8}, {15, 9, 0}, {16, 10, 216}
    };
    for (auto t : tests)
        if (!Enumeration(t).run()) return EXIT_FAILURE;
}
