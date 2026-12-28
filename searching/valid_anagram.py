"""
Valid Anagram (LeetCode 242)
Approach: Character frequency counting using a dictionary.

Time Complexity: O(n)
Space Complexity: O(1) for lowercase English letters.
"""


def is_anagram(s, t):
    if len(s) != len(t):
        return False

    count = {}

    for char in s:
        count[char] = count.get(char, 0) + 1

    for char in t:
        if char not in count or count[char] == 0:
            return False

        count[char] -= 1

    return True


if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") == True
    assert is_anagram("rat", "car") == False
    assert is_anagram("listen", "silent") == True
    assert is_anagram("a", "a") == True
    assert is_anagram("ab", "a") == False

    print("All tests passed")
