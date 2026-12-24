# LeetCode 217. A set drops repeats, so compare sizes. O(n) time and space.
def contains_duplicate(nums):
    return len(set(nums)) != len(nums)

assert contains_duplicate([1, 2, 3, 1])
assert not contains_duplicate([1, 2, 3])
