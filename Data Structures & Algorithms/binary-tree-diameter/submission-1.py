# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def diameterHelper(self, root):
        if not root:
            return (-1, 0) #height, max
        
        leftHeight, leftMax = self.diameterHelper(root.left)
        rightHeight, rightMax = self.diameterHelper(root.right)

        
        return (max(leftHeight, rightHeight) + 1, max([leftMax, rightMax, leftHeight + rightHeight + 2]))

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        return self.diameterHelper(root)[1]