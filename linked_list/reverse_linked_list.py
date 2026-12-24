# LeetCode 206. Point each node back to the previous one. O(n) time, O(1) space.
class Node:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def reverse(head):
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev

r = reverse(Node(1, Node(2, Node(3))))
assert [r.val, r.next.val, r.next.next.val] == [3, 2, 1]
