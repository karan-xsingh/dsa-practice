"""
Best Time to Buy and Sell Stock (LeetCode 121)
Approach: track the lowest price so far and the best profit from
selling at today's price. Time: O(n), Space: O(1)
"""


def max_profit(prices):
    lowest = float("inf")
    best = 0
    for price in prices:
        lowest = min(lowest, price)
        best = max(best, price - lowest)
    return best


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([2, 4, 1]) == 2
    assert max_profit([]) == 0
    print("All tests passed")
