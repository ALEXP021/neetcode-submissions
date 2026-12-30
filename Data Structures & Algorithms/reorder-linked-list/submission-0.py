# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1. Найти середину (slow встанет на конец первой половины)
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 2. Развернуть вторую половину
        second = slow.next
        slow.next = None          # отрезаем первую половину от второй
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        # prev — голова перевёрнутой второй половины

        # 3. Слить змейкой
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2
        