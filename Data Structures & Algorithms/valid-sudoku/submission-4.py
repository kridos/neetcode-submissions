from collections import Counter, defaultdict

class Solution:

    def containsDuplicates(self, freq_map):
        for key, value in freq_map.items():
                if key != "." and value > 1:
                    return True
        return False

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            freq_map = Counter(row)
            if self.containsDuplicates(freq_map):
                return False

        for col in range(9):
            map = defaultdict(int)
            for row in range(9):
                map[board[row][col]] += 1
                
            if self.containsDuplicates(map):
                return False
            

        square_indices = [0, 3, 6]

        for i in square_indices:
            for j in square_indices:
                map = defaultdict(int)
                for row_adder in range(0, 3):
                    for col_adder in range(0, 3):
                        map[board[i + row_adder][j + col_adder]] += 1

                if self.containsDuplicates(map):
                    return False
            


        return True
        