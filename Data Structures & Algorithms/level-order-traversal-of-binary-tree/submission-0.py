# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        levelOrder = []
        if not root:
            return levelOrder

        queue = deque([root])

        while queue:
            newList = []
            for _ in range(len(queue)):
                currNode = queue.popleft()
                newList.append(currNode.val)

                if currNode.left:
                    queue.append(currNode.left)
                if currNode.right:
                    queue.append(currNode.right)

            levelOrder.append(newList)

        return levelOrder