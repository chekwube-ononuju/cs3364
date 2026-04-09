"""
CS 3364 Project - Part 2: Intergalactic Zoo Trip (0/1 Knapsack)
Dynamic Programming solution to maximize biodiversity score.
"""


def knapsack_01(weights, values, W, item_ids):
    """
    Solve the 0/1 Knapsack problem using dynamic programming.

    Parameters:
        weights  : list of item weights
        values   : list of item biodiversity scores
        W        : maximum luggage weight
        item_ids : list of item ID labels

    Returns:
        max_value     : maximum biodiversity score achievable
        dp            : the full DP table (for analysis)
    """
    n = len(weights)

    # dp[i][w] = max biodiversity score using items 1..i with capacity w
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wi = weights[i - 1]
        vi = values[i - 1]
        for w in range(W + 1):
            # Don't take item i
            dp[i][w] = dp[i - 1][w]
            # Take item i (if it fits)
            if wi <= w and dp[i - 1][w - wi] + vi > dp[i][w]:
                dp[i][w] = dp[i - 1][w - wi] + vi

    max_value = dp[n][W]
    return max_value, dp


def find_all_optimal_solutions(weights, values, W, item_ids):
    """
    Find ALL combinations of items that achieve the maximum score.
    Uses backtracking on the DP table.
    """
    n = len(weights)
    max_value, dp = knapsack_01(weights, values, W, item_ids)

    solutions = []

    def backtrack(i, w, current_items):
        if i == 0:
            if w >= 0:
                solutions.append(list(current_items))
            return

        # Check if we can skip item i
        if dp[i - 1][w] == dp[i][w]:
            backtrack(i - 1, w, current_items)

        # Check if we can include item i
        wi = weights[i - 1]
        vi = values[i - 1]
        if wi <= w and dp[i - 1][w - wi] + vi == dp[i][w]:
            current_items.append(item_ids[i - 1])
            backtrack(i - 1, w - wi, current_items)
            current_items.pop()

    backtrack(n, W, [])

    # Remove duplicate solutions
    unique = []
    seen = set()
    for sol in solutions:
        key = tuple(sorted(sol))
        if key not in seen:
            seen.add(key)
            unique.append(sorted(sol))

    return max_value, unique, dp


def print_dp_table(dp, weights, values, item_ids, W):
    """Print the DP table for reference."""
    n = len(weights)
    print("\nDP Table (rows = items 0..n, columns = capacity 0..W):")
    header = "     w: " + " ".join(f"{w:5d}" for w in range(W + 1))
    print(header)
    print("-" * len(header))
    for i in range(n + 1):
        label = f"i={i}" if i > 0 else "i=0"
        row = f"{label:>5s}: " + " ".join(f"{dp[i][w]:5d}" for w in range(W + 1))
        print(row)


# ─── Main ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # Equipment data from the problem
    item_ids = [1, 2, 3, 4, 5]
    weights  = [6, 4, 5, 3, 7]
    values   = [1600, 1000, 1800, 1200, 2000]
    W = 18

    print("=" * 60)
    print("PART 2: Intergalactic Zoo Trip - 0/1 Knapsack")
    print("=" * 60)
    print(f"\nItems:")
    print(f"{'ID':>4s} {'Weight':>8s} {'Score':>8s}")
    for i in range(len(item_ids)):
        print(f"{item_ids[i]:>4d} {weights[i]:>8d} {values[i]:>8d}")
    print(f"\nLuggage Weight Limit W = {W}")

    max_val, all_solutions, dp = find_all_optimal_solutions(
        weights, values, W, item_ids
    )

    print(f"\nMaximum Biodiversity Score: {max_val}")

    print(f"\nAll Optimal Item Combinations ({len(all_solutions)} found):")
    for idx, sol in enumerate(all_solutions, 1):
        total_w = sum(weights[item_ids.index(i)] for i in sol)
        total_v = sum(values[item_ids.index(i)] for i in sol)
        print(f"  Solution {idx}: Items {sol}, "
              f"Total Weight = {total_w}, Total Score = {total_v}")

    print_dp_table(dp, weights, values, item_ids, W)
    print("=" * 60)
