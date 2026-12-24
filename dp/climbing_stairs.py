# LeetCode 70. ways(n) = ways(n-1) + ways(n-2). O(n) time, O(1) space.
def climb_stairs(n):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b

assert climb_stairs(2) == 2
assert climb_stairs(5) == 8
