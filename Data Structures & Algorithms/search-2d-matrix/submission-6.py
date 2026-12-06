class Solution:

    def convertToMatrixIndex(self, num, width):
        row = num // width
        col = num % width

        return (row, col)

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        height = len(matrix)
        width = len(matrix[0])

        left = 0
        right = height * width - 1

        while left <= right:
            middle = left + (right - left) // 2
            r, c = self.convertToMatrixIndex(middle, width)

            if matrix[r][c] == target:
                return True
            elif matrix[r][c] > target:
                right = middle - 1
            else:
                left = middle + 1

        return False
        