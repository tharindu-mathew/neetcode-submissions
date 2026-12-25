# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class NodeW:
    def __init__(self, node: ListNode):
        self.node = node

    def __lt__(self, other):
        return self.node.val < other.node.val


class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []

        for lnode in lists:
            while lnode:
                heapq.heappush(heap, NodeW(lnode))
                lnode = lnode.next

        dummy = ListNode()
        head = dummy
        
        for _ in range(len(heap)):
            nodew = heapq.heappop(heap)
            head.next = nodew.node
            head = head.next

        return dummy.next
