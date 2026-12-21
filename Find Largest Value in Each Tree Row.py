#Problem 2

# Create a queue and push the root.
# While the queue is not empty: For each node in the level, Pop it from the queue.
#                               Update curMax row value.
#                               Push its left child, then right child (if they exist).
# After finishing the level, append row max value to the level_max list.
# Return the level_max list containing all largest value in each tree row.


#T: O(n)
#S: O(n)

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
        q = deque()
        q.append(root)
        level_max = []

        while q:
            curMax = float("-inf")
            for i in range(len(q)):
                curr = q.popleft()
                curMax = max(curMax, curr.val)

                if curr.left:
                    q.append(curr.left)

                if curr.right:
                    q.append(curr.right)

            level_max.append(curMax)

        return level_max