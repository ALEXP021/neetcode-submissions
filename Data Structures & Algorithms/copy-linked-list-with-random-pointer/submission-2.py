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

        # Шаг 1: вставляем копию после каждого оригинала
        # A -> A' -> B -> B' -> C -> C' -> ...
        curr = head
        while curr:
            copy = Node(curr.val)
            copy.next = curr.next
            curr.next = copy
            curr = copy.next

        # Шаг 2: проставляем random у копий
        # copy.random = curr.random.next (копия того, на что указывает random)
        curr = head
        while curr:
            if curr.random:
                curr.next.random = curr.random.next
            curr = curr.next.next

        # Шаг 3: расплетаем — восстанавливаем оригинал и строим копию
        new_head = head.next
        curr = head
        while curr:
            copy = curr.next
            curr.next = copy.next           # оригинал: пропускаем копию
            copy.next = copy.next.next if copy.next else None  # копия: смотрим через один
            curr = curr.next

        return new_head
        