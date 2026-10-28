class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # max_count=0
        # max_count_number=0
        # hashmap={}
        # for ele in nums:
        #     hashmap[ele]=hashmap.get(ele,0)+1
        

        # for num,count in hashmap.items():
        #     if count > max_count:
        #         max_count=count
        #         max_count_number = num
        

        # return max_count_number if max_count >= len(nums)//2  else None

        count=0
        cand=None
        for ele in nums:
            if count == 0 :
                count=1
                cand = ele
            
            elif  ele != cand :
                count -= 1
            
            else:
                count+= 1
            
    
        return cand



       



        

        

