# LeetCode 242. Anagrams have the same character counts. O(n) time.
from collections import Counter

def is_anagram(s, t):
    return Counter(s) == Counter(t)

assert is_anagram("anagram", "nagaram")
assert not is_anagram("rat", "car")
