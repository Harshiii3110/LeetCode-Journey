class Solution(object):
    def projectionArea(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        n = len(grid)

        top = 0
        front = 0
        side = 0

        for i in range(n):
            front += max(grid[i])

            for j in range(n):
                if grid[i][j] > 0:
                    top += 1

        for j in range(n):
            column_max = 0

            for i in range(n):
                column_max = max(column_max, grid[i][j])

            side += column_max

        return top + front + side
