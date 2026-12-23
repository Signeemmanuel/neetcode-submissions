# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        is_height_balanced_list = []

        def depth_first_search(node: Optional[TreeNode]) -> int:
            if not node:
                return 0
            
            left_height = depth_first_search(node.left)
            right_height = depth_first_search(node.right)

            is_height_balanced = abs(left_height - right_height) <= 1
            is_height_balanced_list.append(is_height_balanced)

            return 1 + max(left_height, right_height)
        
        depth_first_search(node=root)
        return all(is_height_balanced_list)