class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        l, r = 0, len(heights) - 1
        
        while l < r:
            area = min(heights[l], heights[r]) * (r - l)

            res = max(res, area)

            if heights[l] < heights[r]:
                l += 1

            else:
                r -= 1 


        
        return res               





































         
        # res = 0
        # l, r = 0, len(heights) - 1

        # while l < r:
        #     area = (r - l) * min(heights[l], heights[r])
        #     res = max(res, area)
        #     if heights[l] < heights[r]:
        #         l += 1
        #     else:
        #         r -= 1
        # return res            
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
        # ans = float('-inf')

        # i = 0
        # j = len(heights) - 1

        # while i < j:
        #     ans = max(ans, (j - i) * min(heights[i], heights[j]))

        #     if heights[i] < heights[j]:
        #         i += 1
        #     else:
        #         j -= 1
        # return ans