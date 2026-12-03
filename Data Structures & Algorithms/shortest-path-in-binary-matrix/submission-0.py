class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] or grid[n-1][n-1]:
            return -1

        visit = set((0, 0))
        q = deque([(0, 0)])
        length = 0
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1],
                        [1, 1], [1, -1], [-1, 1], [-1, -1]]

        while q:
            for _ in range(len(q)):
                row, col = q.popleft()
                if row == n - 1 and col == n - 1:
                    length += 1
                    return length

                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    if 0 <= r < n and 0 <= c < n  and grid[r][c] == 0 and (r, c) not in visit:
                        q.append((r, c))
                        visit.add((r, c))

            length += 1

        return -1

        