"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:
        if not head:
            return None

        # Проход 1: создаём копии всех узлов, словарь оригинал -> копия
        mapping = {}
        curr = head
        while curr:
            mapping[curr] = Node(curr.val)
            curr = curr.next

        # Проход 2: проставляем next и random у копий
        curr = head
        while curr:
            copy = mapping[curr]
            copy.next = mapping.get(curr.next)      # .get вернёт None, если curr.next is None
            copy.random = mapping.get(curr.random)
            curr = curr.next

        return mapping[head]
        