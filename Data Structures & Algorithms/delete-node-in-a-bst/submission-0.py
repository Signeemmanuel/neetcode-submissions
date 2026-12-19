from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def searchNode(self, root: Optional[TreeNode], parent: Optional[TreeNode], key: int) -> tuple[Optional[TreeNode], Optional[TreeNode]]:
        if not root:
            return root, parent

        current = root
        while current:
            if key == current.val:
                return current, parent
            elif key < current.val:
                parent = current
                current = current.left
            else:
                parent = current
                current = current.right
                
        return None, parent
            

    def searchSmallestNodeInSubTree(self, root: Optional[TreeNode], parent: Optional[TreeNode]) -> tuple[Optional[TreeNode], Optional[TreeNode]]:
        if not root:
            return root, parent

        current = root
        currentParent = parent

        # In a BST, the smallest node is found by traversing left repeatedly
        while current.left:
            currentParent = current
            current = current.left

        smallestNode = current
        smallestNodeParent = currentParent

        return smallestNode, smallestNodeParent
            

    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        node, parent = self.searchNode(root=root, key=key, parent=None)
        
        # If key does not exist in the tree
        if node is None:
            return root
            
        print(f"node.val: {node.val}, parent.val: {parent.val if parent else None}")

        # Case 1: Leaf Node
        if not node.left and not node.right:
            if not parent:
                return None
            if parent.left == node:
                parent.left = None
            else:
                parent.right = None
            node = None

        # Case 2: Has Children
        else:
            
            # Case 2.1: Has only one child
            if (not node.left) or (not node.right):
                child = node.right if node.right else node.left

                # Case 2.1.1: Only has a right child
                if node.right:
                    if not parent:
                        root = child
                    elif parent.left == node:
                        parent.left = child
                    else:
                        parent.right = child
                    
                # Case 2.1.2: Only has a left child
                else: 
                    if not parent:
                        root = child
                    elif parent.left == node:
                        parent.left = child
                    else:
                        parent.right = child
                node = None

            # Case 2.2: has two children
            elif node.left and node.right:
                smallestRightNode, smallestRightNodeParent = self.searchSmallestNodeInSubTree(root=node.right, parent=node)
                print(f"smallestRightNode.val: {smallestRightNode.val}, smallestRightNodeParent.val: {smallestRightNodeParent.val} ")
                
                # Cutting bond 
                if smallestRightNodeParent != node:
                    smallestRightNodeParent.left = smallestRightNode.right
                    smallestRightNode.right = node.right

                smallestRightNode.left = node.left

                if not parent:
                    root = smallestRightNode
                elif parent.right == node:
                    parent.right = smallestRightNode
                    print(f"Updates right - parent.right.val: {parent.right.val}, smallestRightNode.val: {smallestRightNode.val}")
                    
                # Case 2.1.2: Only has a left child
                else: 
                    parent.left = smallestRightNode
                    print(f"Updates left - parent.left.val: {parent.left.val}, smallestRightNode.val: {smallestRightNode.val}")
                  
                node.left, node.right = None, None
                print(smallestRightNode.val, smallestRightNodeParent.val)

        return root