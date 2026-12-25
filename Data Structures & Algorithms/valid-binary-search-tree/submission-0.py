# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.helper(root)[2]
        
    def helper(self, root: Optional[TreeNode]) -> (int, int, bool):
        if not root:
            return float('inf'), float('-inf'), True
        if (root):
            lmin, lmax, islValid = self.helper(root.left)
            rmin, rmax, isRValid = self.helper(root.right)
            
            return min(lmin, root.val), max(rmax, root.val), islValid and isRValid and (root.val > lmax) and (root.val < rmin)
