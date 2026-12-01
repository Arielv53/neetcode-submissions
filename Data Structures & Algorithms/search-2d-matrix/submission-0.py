class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for r in range(len(matrix)): # loop thru every row
            for c in range(len(matrix[0])): # for each row, loop thru every column
                if matrix[r][c] == target:
                    return True
        return False