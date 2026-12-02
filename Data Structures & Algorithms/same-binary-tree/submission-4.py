# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if (not p and q) or (p and not q):
            print("One tree smaller")
            return False
        
        if not p and not q:
            print("Both tree same")
            return True

        if p.val != q.val:
            print("Value not same", p.val, q.val)
            return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)