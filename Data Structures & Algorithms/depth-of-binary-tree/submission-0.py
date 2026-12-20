# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        
        queue = deque([root])
        depth = deque([1])
        deepest_depth = 1

        while queue:
            current = queue.popleft()
            d = depth.popleft()
            if d > deepest_depth:
                deepest_depth = d

            if current.left:
                queue.append(current.left)
                depth.append(d+1)
            if current.right:
                queue.append(current.right)
                depth.append(d+1)
        
        return deepest_depth