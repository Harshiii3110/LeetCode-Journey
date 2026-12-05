class Solution(object):
    def surfaceArea(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        n = len(grid)
        area = 0

        for i in range(n):
            for j in range(n):
                h = grid[i][j]

                if h == 0:
                    continue

                # Top and bottom faces
                area += 2

                # Four side faces
                # Up
                area += max(h - (grid[i - 1][j] if i > 0 else 0), 0)

                # Down
                area += max(h - (grid[i + 1][j] if i < n - 1 else 0), 0)

                # Left
                area += max(h - (grid[i][j - 1] if j > 0 else 0), 0)

                # Right
                area += max(h - (grid[i][j + 1] if j < n - 1 else 0), 0)

        return area
