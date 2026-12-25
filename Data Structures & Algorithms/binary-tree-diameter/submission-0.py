# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.maxDiameter = 0

        def depth(root):
            leftDepth = 0
            rightDepth = 0

            if root.left is None and root.right is None:
                return 1

            if root.left is not None:
                leftDepth = depth(root.left)
            
            if root.right is not None:
                rightDepth = depth(root.right)

            self.maxDiameter = max(self.maxDiameter, leftDepth + rightDepth)
            return max(leftDepth, rightDepth) + 1
        
        depth(root)
        return self.maxDiameter

