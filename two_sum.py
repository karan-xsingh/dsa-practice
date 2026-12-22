"""
Two Sum (LeetCode 1)
Return the indices of the two numbers that add up to target.

Approach: store each number's index in a hash map. For every number,
check whether its partner (target - number) has already been seen.
Time: O(n) average, Space: O(n)
"""


def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        partner = target - num
        if partner in seen:
            return [seen[partner], i]
        seen[num] = i
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2], 10) == []
    print("All tests passed")
