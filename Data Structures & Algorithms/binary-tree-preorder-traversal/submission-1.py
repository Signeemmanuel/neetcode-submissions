# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        stack = []
        traversed_list = []
        current = root

        while current :
            traversed_list.append(current.val)
            if current.right:
                stack.append(current.right)
            current = current.left 
            if (not current) and (stack):
                current = stack.pop()          
        return traversed_list
        