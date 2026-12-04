# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        return self.goodNodesHelper(root, float('-inf'))

    def goodNodesHelper(self, root, maxVal):
        if not root:
            return 0

        elif root.val >= maxVal:
            return 1 + self.goodNodesHelper(root.left, root.val) + self.goodNodesHelper(root.right, root.val)

        else:
            return self.goodNodesHelper(root.left, maxVal) + self.goodNodesHelper(root.right, maxVal)
        