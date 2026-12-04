# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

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

    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        rightSide = []
        levelOrder = self.levelOrder(root)
        for level in levelOrder:
            rightSide.append(level[-1])

        return rightSide
        