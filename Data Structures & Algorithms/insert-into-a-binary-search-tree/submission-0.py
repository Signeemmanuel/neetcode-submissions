# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def searchAndInsert(self, node: TreeNode, val:int):   
        if (val < node.val):
            if (node.left is None):
                node.left = TreeNode(val=val)
                return 
            return self.searchAndInsert(node.left, val)
        else:
            if node.right is None:
                node.right = TreeNode(val=val)
                return
            return self.searchAndInsert(node.right, val)
    

    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root is None:
            return TreeNode(val)
        else:
            self.searchAndInsert(node=root, val=val)
        return root 
        


    