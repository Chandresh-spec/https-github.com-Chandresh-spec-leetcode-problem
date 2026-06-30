from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lookup={}
        for i in range(len(nums)):
            if target-nums[i] in lookup.keys():
                return [lookup[target-nums[i]],i]
            
            lookup[nums[i]]=i
        

        return -1
        
        

        
           