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

        stack = [[root, 1]]
        deepest_depth = 1
        
        while stack:
            current, depth = stack.pop()
            deepest_depth = max(deepest_depth, depth)

            if current.left:
                stack.append([current.left, depth + 1])

            if current.right:
                stack.append([current.right, depth + 1] )
        
        return deepest_depth
