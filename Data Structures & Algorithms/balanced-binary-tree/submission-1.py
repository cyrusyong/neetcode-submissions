# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def traverse(root):
            left_height = 0
            right_height = 0
            left_balanced = True
            right_balanced = True

            if root is None:
                return True, 0

            if root.left is not None:
                left_balanced, left_height = traverse(root.left)
            if root.right is not None:
                right_balanced, right_height = traverse(root.right)

            if left_balanced and right_balanced and abs(left_height - right_height) <= 1:
                return True, max(left_height, right_height) + 1
            else:
                return False, 0

        print(traverse(root))
        return traverse(root)[0]



