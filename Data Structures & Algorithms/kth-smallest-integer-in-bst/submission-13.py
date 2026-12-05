# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.k = k

        def dfs(node):
            if not node:
                return None

            # 1. Search the left subtree
            left = dfs(node.left)

            # 2. If the answer was found in the left subtree,
            # return it immediately
            if left is not None:
                return left

            # 3. Process the current node
            self.k -= 1

            if self.k == 0:
                return node.val

            # 4. Search the right subtree
            return dfs(node.right)

        return dfs(root)