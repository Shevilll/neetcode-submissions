class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])

        count = 0

        def dfs(r, c):
            if (min(r, c) < 0 or r >= rows or c >= cols or grid[r][c] == "0"):
                return 0


            grid[r][c] = "0"

            dfs(r + 1, c)   
            dfs(r - 1, c)   
            dfs(r, c + 1)   
            dfs(r, c - 1)  


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    dfs(r,c)

        return count                  







































         
        # rows, cols = len(grid), len(grid[0])

        # count = 0

        # def dfs(r, c):
        #     if r < 0 or r >= rows or c < 0 or c >= cols:
        #         return 0

        #     if grid[r][c] == "0":
        #         return


        #     grid[r][c] = "0"  

        #     dfs( r + 1, c)
        #     dfs( r - 1, c)      
        #     dfs( r, c + 1)      
        #     dfs( r, c - 1)
            
        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == "1":
        #             count += 1 
        #             dfs(r, c)

        # return count               












































        # ROWS, COLS = len(grid), len(grid[0])

        # def dfs(r, c):
        #     if min(r, c) < 0 or r == ROWS or c == COLS or grid[r][c] == 0:
        #         return
            
        #     grid[r][c] = "0"

        #     dfs(r + 1, c)
        #     dfs(r - 1, c)
        #     dfs(r, c + 1)
        #     dfs(r, c - 1)
        

        # res = 0

        # for r in range(ROWS):
        #     for c in range(COLS):
        #         if grid[r][c] == "1":
        #             res += 1
        #             dfs(r, c)
            
        # return res