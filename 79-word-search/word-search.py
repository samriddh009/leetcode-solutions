class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m, n = len(board), len(board[0])

        def fun(i, j, k):
            if k == len(word):
                return True

            if i < 0 or j < 0 or i >= m or j >= n:
                return False

            if board[i][j] != word[k]:
                return False

            ch = board[i][j]
            board[i][j] = '#'

            ans = (fun(i+1, j, k+1) or
                   fun(i-1, j, k+1) or
                   fun(i, j+1, k+1) or
                   fun(i, j-1, k+1))

            board[i][j] = ch

            return ans

        for i in range(m):
            for j in range(n):
                if fun(i, j, 0):
                    return True

        return False
