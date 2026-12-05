# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.array = []
        
    def inorder(self, node : Optional[TreeNode]):
        if not node: 
            return
        
        self.inorder(node.left)
        self.array.append(node.val)
        self.inorder(node.right)
        

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.inorder(root)
        # print(self.array, k)
        return self.array[k - 1]

