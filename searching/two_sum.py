"""
Two Sum (LeetCode 1)
Approach: Use a dictionary (HashMap) to store previously
seen numbers and their indices.
For each number, check whether target - num exists.

Time: O(n), Space: O(n)
"""


def two_sum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]

    print("All tests passed")
