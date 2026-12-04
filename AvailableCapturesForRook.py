class Solution(object):
    def numRookCaptures(self, board):
        """
        :type board: List[List[str]]
        :rtype: int
        """
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        rook_row = 0
        rook_col = 0

        for i in range(8):
            for j in range(8):
                if board[i][j] == 'R':
                    rook_row = i
                    rook_col = j
                    break

        count = 0

        for dr, dc in directions:
            r = rook_row + dr
            c = rook_col + dc

            while 0 <= r < 8 and 0 <= c < 8:
                if board[r][c] == 'p':
                    count += 1
                    break

                elif board[r][c] == 'B':
                    break

                r += dr
                c += dc

        return count
