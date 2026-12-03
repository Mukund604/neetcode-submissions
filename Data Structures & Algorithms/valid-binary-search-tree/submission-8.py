# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def validate(self, node : Optional[TreeNode], lower : int, upper : int) -> bool:
        if not node:
            return True
        if not lower < node.val < upper:
            return False

        left = self.validate(node.left, lower, node.val)
        right = self.validate(node.right, node.val, upper)
        return left and right
        

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        lower = float('-inf')
        upper = float('inf')
        return self.validate(root, lower, upper)

        

        



        
        