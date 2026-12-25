# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#	   subRoot empty	                                             subRoot has nodes
#root empty	True, since empty matches empty	                         False, since there's nothing left to search
#root has nodes	True, since an empty tree fits inside anything	     do the real work

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def same(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
            if (not a and not b):
                return True
            if (not a or not b or a.val != b.val):
                return False

            return same(a.left, b.left) and same(a.right, b.right)

        if not subRoot:
            return True
        if not root:
            return False

        if same(root, subRoot):
            return True
        else:
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)