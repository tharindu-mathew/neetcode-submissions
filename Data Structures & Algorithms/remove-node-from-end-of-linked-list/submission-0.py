# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        slow = head
        fast = head
        for i in range(n):
            fast = fast.next

        if not fast:
            return head.next
        #print(slow.val, fast.val)

        while (fast and fast.next):
            slow = slow.next
            fast = fast.next

        #print("after move", slow.val)

        slow.next = slow.next.next

        return head