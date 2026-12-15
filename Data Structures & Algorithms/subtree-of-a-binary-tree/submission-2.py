# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   

    def checkSubtree(self, root, subRoot):
        if not root and subRoot or not subRoot and root:
            return False
        
        elif not root and not subRoot:
            return True

        else:
            return self.checkSubtree(root.left, subRoot.left) and self.checkSubtree(root.right, subRoot.right) and root.val == subRoot.val
        

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        stack = [root]

        while stack:
            currNode = stack.pop()
            if currNode.left:
                stack.append(currNode.left)
            if currNode.right:
                stack.append(currNode.right)

            if currNode.val == subRoot.val:
                if self.checkSubtree(currNode, subRoot):
                    return True

        return False
        

        