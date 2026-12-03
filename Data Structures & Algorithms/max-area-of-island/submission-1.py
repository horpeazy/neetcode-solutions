class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        visited = set()
        areas = []

        def bfs(r, c):
            area = 0
            q = deque()
            visited.add((r, c))
            q.append((r, c))

            directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

            while q:
                for _ in range(len(q)):
                    row, col = q.popleft()
                    area += 1
                    
                    for dr, dc in directions:
                        r, c = row + dr, col + dc
                        if (r in range(rows) and c in range(cols)
                            and grid[r][c] == 1 and (r, c) not in visited):
                            q.append((r, c))
                            visited.add((r, c))

            return area


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visited:
                    area = bfs(r, c)
                    areas.append(area)

        return max(areas) if areas else 0