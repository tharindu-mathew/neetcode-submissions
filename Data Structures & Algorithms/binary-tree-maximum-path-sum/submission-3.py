# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float('-inf')

        def helper(root: Optional[TreeNode]) -> int:
            nonlocal res
            if not root:
                return 0
            
            left_arm = max(helper(root.left), 0)
            right_arm = max(helper(root.right), 0)

            max_val = root.val + left_arm + right_arm
            
            res = max(res, max_val)

            return max(left_arm + root.val, right_arm + root.val)

        helper(root)
        
        return res