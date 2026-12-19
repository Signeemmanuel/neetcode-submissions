# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        traversed_list = []
        
        def inorder(node: Optional[TreeNode]):
            if node is None:
                return None

            inorder(node=node.left)
            traversed_list.append(node.val)
            inorder(node=node.right)
        
        inorder(node=root)

        return traversed_list