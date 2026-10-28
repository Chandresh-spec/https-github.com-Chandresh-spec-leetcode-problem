#  kadness algorithm
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # maxi=float('-inf')
        # n=len(nums)
        # for i in range(n):
        #     count=0
        #     for j in range(i,n):
        #         count+= nums[j]

        #         maxi=max(maxi,count)
        
        # return maxi


        current_count= 0

        max_subsum_count = float('-inf')

        for ele in nums:
            
            current_count += ele

            if current_count > max_subsum_count:
                max_subsum_count = current_count
            
            if current_count < 0 :
                current_count = 0
        
        return max_subsum_count
        
      
        
        
