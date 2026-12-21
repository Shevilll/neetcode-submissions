class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        count = 0
        curr_sum = 0
        pref_sum = {0 : 1}

        for n in nums:
            curr_sum += n
            diff = curr_sum - k
            if diff in pref_sum:
                count += pref_sum[diff]

            pref_sum[curr_sum] = pref_sum.get(curr_sum, 0) + 1


        return count        











































        
        # count = 0
        # curr_sum = 0
        # pref_sum = {0:1}

        # for n in nums:
        #     curr_sum += n
        #     diff = curr_sum - k
        #     if diff in pref_sum:
        #         count += pref_sum[diff]

        #     pref_sum[curr_sum] = pref_sum.get(curr_sum, 0) + 1

        # return count        




































        
        # prefix = {0:1}        
        # p = []
        # pre = 0
        # ans = 0
        # for i in range(len(nums)):
        #     pre += nums[i]
        #     p.append(pre)
        #     if p[i] - k in prefix:
        #         ans += prefix[p[i] - k]
        #     if pre in prefix:
        #         prefix[pre] += 1
        #     else:
        #         prefix[pre] = 1

        
        
        # return ans

