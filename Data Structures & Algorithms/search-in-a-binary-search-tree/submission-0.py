# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root:
            return None

        current = root
        while(True):
            if val == current.val:
                return current
            if (not current.left) and (not current.right):
                return None
            
            current = current.left if val < current.val else current.right
            
        