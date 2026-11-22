# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        num = 0
        i = 1
        while l1:
            num += l1.val * i
            l1 = l1.next
            i *= 10

        i = 1
        while l2:
            num += l2.val * i
            l2 = l2.next
            i *= 10

        if num == 0:
            return ListNode(0)

        temp_head = ListNode()
        head = temp_head
        while num != 0:
            node = ListNode(num % 10)
            head.next = node
            head = head.next
            num //= 10

        return temp_head.next