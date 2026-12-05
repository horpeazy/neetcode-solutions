class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        time = 0
        fruits = 0
        q = deque()
        R, C = len(grid), len(grid[0])

        for r in range(R):
            for c in range(C):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fruits += 1

        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        while q and fruits > 0:
            for i in range(len(q)):
                row, col = q.popleft()

                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    if (0 <= r < R and 0 <= c < C
                        and grid[r][c] == 1):
                            q.append((r, c))
                            grid[r][c] = 2
                            fruits -= 1

            time += 1

        return time if fruits == 0 else -1