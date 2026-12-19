# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        traversed_list = []

        def postorder(node: Optional[TreeNode]):
            if node is None:
                return
            
            postorder(node=node.left)
            postorder(node=node.right)
            traversed_list.append(node.val)
        
        postorder(node=root)
        return traversed_list
