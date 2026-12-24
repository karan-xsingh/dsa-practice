"""
Valid Parentheses (LeetCode 20)
Approach: push opening brackets on a stack. Each closing bracket
must match the one on top. Time: O(n), Space: O(n)
"""


def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


if __name__ == "__main__":
    assert is_valid("()[]{}")
    assert is_valid("{[()]}")
    assert not is_valid("(]")
    assert not is_valid("((")
    assert not is_valid("]")
    print("All tests passed")
