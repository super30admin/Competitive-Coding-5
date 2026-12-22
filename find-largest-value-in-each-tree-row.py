# Time Complexity : O(n)
# Space Complexity : O(n)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Do BFS and at each level take the max of the node values at that level

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
        
        q = deque([root])
        res = []

        while q:
            levelMax = float("-inf")
            l = len(q)
            for _ in range(l):
                node = q.popleft()
                levelMax = max(node.val, levelMax)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(levelMax)
        return res
