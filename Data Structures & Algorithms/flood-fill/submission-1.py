class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        orig = image[sr][sc]
        R, C = len(image), len(image[0])
        visited = set()
        
        def dfs(r, c):
            if r < 0 or c < 0 or r >= R or c >= C:
                return

            if image[r][c] != orig or (r, c) in visited:
                return

            visited.add((r,  c))
            image[r][c] = color

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

            visited.remove((r, c))

        dfs(sr, sc)
        return image

            