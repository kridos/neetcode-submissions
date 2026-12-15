# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def balancedHelper(self, root):
        if not root:
            return (-1, True)

        leftHeight, leftBalance = self.balancedHelper(root.left)
        rightHeight, rightBalance = self.balancedHelper(root.right)

        
        return (max(leftHeight, rightHeight) + 1, abs(leftHeight - rightHeight) <= 1 and leftBalance and rightBalance)

        

        
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.balancedHelper(root)[1]