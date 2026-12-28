"""
Best Time to Buy and Sell Stock (LeetCode 121)

Approach: Greedy

Time Complexity: O(n)
Space Complexity: O(1)
"""


def max_profit(prices):
    min_price = float('inf')
    profit = 0

    for price in prices:
        if price < min_price:
            min_price = price

        current_profit = price - min_price

        if current_profit > profit:
            profit = current_profit

    return profit


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([1, 2]) == 1
    assert max_profit([2, 4, 1]) == 2
    assert max_profit([3]) == 0

    print("All tests passed")
