class Solution:
    def check(self, nums: List[int]) -> bool:
        count=0
        prev=nums[0]
        n=len(nums)
        for i in range(len(nums)+1):
            i=i%n

            if prev>nums[i]:
                count+=1
            
            prev=nums[i]
        

        return count <=1

        

    
