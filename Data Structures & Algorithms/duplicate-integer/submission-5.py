class Solution:
    def hasDuplicate(self, nums: List[int]) ->bool:
        seen = set()

        for i in nums:
            if i  in seen:
                
                return True




            seen.add(i)    

        else:
            return False    


            

































        # seen = set()
        # for i in nums:
        #     if i in seen:
        #         return True

        #     seen.add(i)
        # else:
        #     return False        

































        # seen = set()
        # for i in nums:
        #     if i in seen:
        #         return True

        #     seen.add(i)
        # return False        
           
            


































         
        # stack = []
        # count = 0
        # for n in nums:
        #     if n in stack:
        #         return True
        #     stack.append(n)
        # return False   

        # seen = set()
        # for n in nums:
        #     if n in seen:
        #         return True
        #     seen.add(n)
        # return False             
                 

            


































        # return len(set(nums)) != len(nums)
        # stack = []
        # for n in nums:
        #     stack.append(nums)
        # if n in stack :
        #     return True 
        # else:
        #     return false        