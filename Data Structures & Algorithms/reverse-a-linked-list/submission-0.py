# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        prev = None
        
        while (head):
            nxt = head.next
            head.next = prev
            prev = head

            # print(head.val)
            head = nxt
            
        
        return prev