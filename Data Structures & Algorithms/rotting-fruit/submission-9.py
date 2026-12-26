class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        fresh = 0
        time = 0
        rows, cols = len(grid), len(grid[0])
        for r in range (rows):
            for c in range (cols):
                if grid[r][c] == 1:
                    fresh += 1

                if grid[r][c] == 2:
                    q.append((r, c))

        directions = [[0, 1],[0, -1], [1, 0], [-1, 0]]
        while q and fresh > 0:
            for i  in range (len(q)):
                r, c = q.popleft()

            
                for dr, dc in directions:
                    row = r + dr
                    col = c + dc
                    if (row < 0 or col < 0 or row >= rows or col >= cols or grid[row][col] != 1):
                        continue

                    grid[row][col] = 2
                    q.append((row,col))
                    fresh -= 1

            time += 1

        return time if fresh == 0 else -1             




        






                
                



        
        















































        # ROWS, COLS = len(grid), len(grid[0])
        # neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        # queue = deque()
        # res = 0

        # fresh = 0

        # for r in range(ROWS):
        #     for c in range(COLS):
        #         if grid[r][c] == 1:
        #             fresh += 1
        #         if grid[r][c] == 2:
        #             queue.append((r, c))

        # while fresh > 0 and queue:
        #     for i in range(len(queue)):
        #         r, c = queue.popleft()
        #         for dr, dc in neighbors:
        #             newr, newc = r + dr, c + dc
        #             if min(newr, newc) < 0 or newr == ROWS or newc == COLS or grid[newr][newc] == 0 or grid[newr][newc] == 2:
        #                 continue
        #             grid[newr][newc] = 2
        #             queue.append((newr, newc))
        #             fresh -= 1
        #     res += 1
                
        # return res if fresh == 0 else -1