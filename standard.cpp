#include <cstdint>
#include <iostream>
#include <vector>

class FenwickTree {
public:
    /**
     * @brief Constructs a Fenwick tree managing a fixed number of elements, initially all zeros.
     *
     * @param elementCount Number of elements the Fenwick tree will manage.
     */
    explicit FenwickTree(int elementCount) {
        initialize(elementCount);
    }

    /**
     * @brief Re-initializes the Fenwick tree with a new size, clearing all values.
     *
     * @param elementCount Number of elements the Fenwick tree will manage.
     */
    void initialize(int elementCount) {
        size_ = elementCount;
        tree_.assign(size_ + 1, 0);
    }

    /**
     * @brief Adds a value to a position (0-based index).
     *
     * @param indexZeroBased Index in the range [0, size_).
     * @param delta Value to add at the index.
     */
    void add(int indexZeroBased, int64_t delta) {
        int indexOneBased = indexZeroBased + 1;
        while (indexOneBased <= size_) {
            tree_[indexOneBased] += delta;
            indexOneBased += indexOneBased & -indexOneBased;
        }
    }

    /**
     * @brief Computes the prefix sum over indices [0, prefixEnd).
     *
     * @param prefixEnd Exclusive end of the prefix, in the range [0, size_].
     * @return Sum of elements in [0, prefixEnd).
     */
    int64_t sumPrefix(int prefixEnd) const {
        int64_t result = 0;
        int indexOneBased = prefixEnd;
        while (indexOneBased > 0) {
            result += tree_[indexOneBased];
            indexOneBased -= indexOneBased & -indexOneBased;
        }
        return result;
    }

    /**
     * @brief Computes the range sum over indices [left, right).
     *
     * @param left Inclusive left boundary, in the range [0, size_].
     * @param right Exclusive right boundary, in the range [0, size_].
     * @return Sum of elements in [left, right).
     */
    int64_t sumRange(int left, int right) const {
        return sumPrefix(right) - sumPrefix(left);
    }

private:
    int size_ = 0;
    std::vector<int64_t> tree_;
};

/**
 * @brief Computes the sum of movement fees over a prefix array on [left, right).
 *
 * @param feePrefix Prefix sums of duplicated fees.
 * @param left Inclusive left boundary.
 * @param right Exclusive right boundary.
 * @return Sum of fees in [left, right).
 */
static int64_t computeFeeSumRange(const std::vector<int64_t>& feePrefix, int left, int right) {
    return feePrefix[right] - feePrefix[left];
}

/**
 * @brief Reads input, simulates the expedition using fast-forwarding and Fenwick trees, and prints total shards.
 *
 * @return Exit code.
 */
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int bayCount = 0;
    int64_t credits = 0;
    std::cin >> bayCount >> credits;

    std::vector<int> pricePerBay(bayCount);
    std::vector<int> feePerBay(bayCount);

    for (int bayIndex = 0; bayIndex < bayCount; bayIndex++) {
        std::cin >> pricePerBay[bayIndex];
    }
    for (int bayIndex = 0; bayIndex < bayCount; bayIndex++) {
        std::cin >> feePerBay[bayIndex];
    }

    const int duplicatedCount = 2 * bayCount;

    // Prefix sums of duplicated movement fees for O(1) range fee queries.
    std::vector<int64_t> feePrefix(duplicatedCount + 1, 0);
    for (int duplicatedIndex = 0; duplicatedIndex < duplicatedCount; duplicatedIndex++) {
        feePrefix[duplicatedIndex + 1] = feePrefix[duplicatedIndex] + feePerBay[duplicatedIndex % bayCount];
    }
    const int64_t fullLapFeeCost = feePrefix[bayCount];

    FenwickTree aliveCountFenwick(duplicatedCount);
    FenwickTree alivePriceFenwick(duplicatedCount);

    std::vector<char> isAlive(bayCount, 1);
    int aliveBayCount = bayCount;

    for (int bayIndex = 0; bayIndex < bayCount; bayIndex++) {
        aliveCountFenwick.add(bayIndex, 1);
        aliveCountFenwick.add(bayIndex + bayCount, 1);
        alivePriceFenwick.add(bayIndex, pricePerBay[bayIndex]);
        alivePriceFenwick.add(bayIndex + bayCount, pricePerBay[bayIndex]);
    }

    int currentBayIndex = 0;
    int64_t totalShardsBought = 0;

    while (aliveBayCount > 0) {
        const int currentDuplicatedIndex = currentBayIndex;
        const int lapEndDuplicatedIndex = currentDuplicatedIndex + bayCount;

        const int64_t alivePricesInLap = alivePriceFenwick.sumRange(currentDuplicatedIndex, lapEndDuplicatedIndex);
        const int64_t lapCost = fullLapFeeCost + alivePricesInLap;

        // Fast-forward full laps when possible.
        if (lapCost <= credits) {
            const int64_t lapCount = credits / lapCost;

            __int128 gainedShards = static_cast<__int128>(lapCount) * static_cast<__int128>(aliveBayCount);
            __int128 spentCredits = static_cast<__int128>(lapCount) * static_cast<__int128>(lapCost);

            totalShardsBought += static_cast<int64_t>(gainedShards);
            credits -= static_cast<int64_t>(spentCredits);
            continue;
        }

        // Full lap is not possible: jump to the farthest reachable point within the next bayCount bays.
        int feasibleLeft = currentDuplicatedIndex;
        int infeasibleRight = currentDuplicatedIndex + bayCount + 1;

        const int64_t baseAlivePricePrefix = alivePriceFenwick.sumPrefix(currentDuplicatedIndex);

        while (infeasibleRight - feasibleLeft > 1) {
            const int candidateMiddle = (feasibleLeft + infeasibleRight) / 2;

            const int64_t buyCost = alivePriceFenwick.sumPrefix(candidateMiddle) - baseAlivePricePrefix;
            const int64_t moveCost = computeFeeSumRange(feePrefix, currentDuplicatedIndex, candidateMiddle);

            if (buyCost + moveCost <= credits) {
                feasibleLeft = candidateMiddle;
            } else {
                infeasibleRight = candidateMiddle;
            }
        }

        const int farthestReachableDuplicatedIndex = feasibleLeft;

        if (farthestReachableDuplicatedIndex > currentDuplicatedIndex) {
            const int64_t buyCost = alivePriceFenwick.sumRange(currentDuplicatedIndex, farthestReachableDuplicatedIndex);
            const int64_t moveCost = computeFeeSumRange(feePrefix, currentDuplicatedIndex, farthestReachableDuplicatedIndex);
            const int64_t gainedShards = aliveCountFenwick.sumRange(currentDuplicatedIndex, farthestReachableDuplicatedIndex);

            totalShardsBought += gainedShards;
            credits -= (buyCost + moveCost);
            currentBayIndex = farthestReachableDuplicatedIndex % bayCount;
        }

        // Apply local rules at the current bay.
        if (isAlive[currentBayIndex]) {
            if (credits >= pricePerBay[currentBayIndex]) {
                credits -= pricePerBay[currentBayIndex];
                totalShardsBought += 1;
            } else {
                // Permanently not buyable: remove the bay from future purchase sums.
                isAlive[currentBayIndex] = 0;
                aliveBayCount--;

                aliveCountFenwick.add(currentBayIndex, -1);
                aliveCountFenwick.add(currentBayIndex + bayCount, -1);
                alivePriceFenwick.add(currentBayIndex, -pricePerBay[currentBayIndex]);
                alivePriceFenwick.add(currentBayIndex + bayCount, -pricePerBay[currentBayIndex]);

                if (aliveBayCount == 0) {
                    break;
                }
            }
        }

        // Try to move to the next bay.
        if (credits < feePerBay[currentBayIndex]) {
            break;
        }
        credits -= feePerBay[currentBayIndex];
        currentBayIndex = (currentBayIndex + 1) % bayCount;
    }

    std::cout << totalShardsBought << "\n";
    return 0;
}