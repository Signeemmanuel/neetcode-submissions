# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if (not root) or (val == root.val):
            return root
        return self.searchBST(root=root.left, val=val) if val < root.val else self.searchBST(root=root.right, val=val)
        