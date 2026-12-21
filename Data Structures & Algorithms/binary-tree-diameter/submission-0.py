# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diameter = 0

        def depth_first_search(node: Optional[TreeNode]) -> int:
            nonlocal max_diameter

            if node is None:
                return 0
            
            left_diameter = depth_first_search(node=node.left)
            right_diameter = depth_first_search(node=node.right)
            max_diameter = max(max_diameter, left_diameter + right_diameter)

            return 1 + max(left_diameter, right_diameter)
            
        depth_first_search(node=root)
        return max_diameter



