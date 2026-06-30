from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            for j in range(len(nums)):

                if j!=i:
                    sum_of=nums[i]+nums[j]

                    if sum_of==target:
                        return [i,j]
            
        return -1
        
        

        
           