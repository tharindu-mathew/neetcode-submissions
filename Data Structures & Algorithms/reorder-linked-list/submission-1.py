# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        slow, fast = head, head
        
        while (fast and fast.next):
            slow = slow.next
            fast = fast.next.next

        rTail = slow
        rHead = slow
        prev = None
        while (rHead):
            tmp = rHead.next
            rHead.next = prev
            prev = rHead
            rHead = tmp
            

        #prev is the reversed new head

        while (prev.next):
            forward = head.next
            reverse = prev.next
            head.next = prev
            prev.next = forward
            head = forward
            prev = reverse

        


        

        