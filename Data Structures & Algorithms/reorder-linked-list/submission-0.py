# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return head

        l, r = head, head
        while l and l.next:
            while r.next:
                prev_r = r
                r = r.next

            prev_r.next = r.next
            r.next = l.next
            l.next = r

            l = l.next.next
            r = r.next

        return head