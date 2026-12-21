# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
        q=deque([root])
        result=[]
        while q:
            size=len(q)
            max_val=float('-inf')
            for _ in range(size):
                curr=q.popleft()
                # print(curr)
                max_val=max(max_val,curr.val)
                print(max_val)
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
            result.append(max_val)
        return result





        
