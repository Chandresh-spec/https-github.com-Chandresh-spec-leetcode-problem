class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        # i=0
        # n=len(nums)
        # while i<=n-1:
        #     correct_index= nums[i]

        #     if nums[i] < n  and nums[i] != nums[correct_index]:
        #         nums[i],nums[correct_index]=nums[correct_index],nums[i]
            
        #     else:
        #         i+=1
        
        


        # for i in range(n):
        #     if i != nums[i]:
        #         return i
        
        # return n


        # xor=0
        # n=len(nums)
        # for i in range(n):
        #     xor^=nums[i]
            
        # for i in range(n+1):
        #     xor^=i
        

        # return xor
        

        n=len(nums)
        for i in range(n+1):
            if i not in nums:
                return i
        
        

