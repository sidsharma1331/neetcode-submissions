class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        ROWS, COLS = len(matrix), len(matrix[0])
        self.s = [[0]*(COLS+1) for i in range(ROWS+1)]
        for i in range(1, ROWS+1):
            t = 0
            # print("outer loop", i)
            for j in range(1, COLS+1):
                # print("inner loop", j)
                t += matrix[i-1][j-1]
                self.s[i][j] = t + self.s[i-1][j]
        print(self.s)

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        bottom = self.s[row2+1][col2+1]
        top = self.s[row1][col2+1]
        left = self.s[row2+1][col1]
        common = self.s[row1][col1]
        return bottom - top - left + common
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)