# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        while curr:
            nxt = curr.next      # 1. запомнили следующий
            curr.next = prev     # 2. развернули ссылку назад
            prev = curr          # 3. сдвинули prev
            curr = nxt           # 4. сдвинули curr
        return prev              # prev теперь — новая голова
        