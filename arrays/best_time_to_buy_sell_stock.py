"""
Best Time to Buy and Sell Stock (LeetCode 121)

Approach:
Track the minimum price seen so far.
Calculate profit by selling at the current price.
Update the maximum profit.

Time: O(n), Space: O(1)
"""


def max_profit(prices):
    min_price = float("inf")
    best_profit = 0

    for price in prices:
        min_price = min(min_price, price)
        profit = price - min_price
        best_profit = max(best_profit, profit)

    return best_profit


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([2, 4, 1]) == 2
    assert max_profit([1, 2]) == 1

    print("All tests passed")
