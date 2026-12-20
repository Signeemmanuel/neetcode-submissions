# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        stack = [root]
        visited = [False]

        while stack:
            current, v = stack.pop(), visited.pop()
            if current:
                if v:
                    continue
                else:
                    stack.append(current)
                    visited.append(True)

                    current.left, current.right = current.right, current.left
                    
                    stack.append(current.left)
                    visited.append(False)

                    stack.append(current.right)
                    visited.append(False)

        return root
        