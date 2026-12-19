# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        traversed_list = []

        def preorder(node: Optional[TreeNode]):
            if node is None:
                return None
            
            traversed_list.append(node.val)
            preorder(node=node.left)
            preorder(node=node.right)

        preorder(node=root)

        return traversed_list