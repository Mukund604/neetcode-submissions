# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque()
        ansArr = []

        q.append(root)

        while q:
            qLen = len(q)
            currArr = []
            for _ in range(qLen):
                currNode = q.popleft()
                if currNode:
                    q.append(currNode.left)
                    q.append(currNode.right)
                    currArr.append(currNode.val)
            if currArr:
                ansArr.append(currArr)
        return ansArr
            
        