class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        rows, cols = len(matrix), len(matrix[0])
        dp = {}  # (r, c) -> longest increasing path starting here

        def dfs(r: int, c: int) -> int:
            if (r, c) in dp:
                return dp[(r, c)]

            res = 1  # Base length: the cell itself
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and matrix[nr][nc] > matrix[r][c]
                ):
                    res = max(res, 1 + dfs(nr, nc))

            dp[(r, c)] = res
            return res

        for r in range(rows):
            for c in range(cols):
                dfs(r, c)

        return max(dp.values())