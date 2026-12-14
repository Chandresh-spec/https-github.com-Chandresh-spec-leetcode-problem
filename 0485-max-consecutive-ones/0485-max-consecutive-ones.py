class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # maxi=0
        # n=len(nums)
        # for i in range(n):
        #     if nums[i] == 1:
        #         count=1
        #         for j in range(i+1,n):
        #             if nums[j] == 0:
        #                 break
                    
        #             count+=1
                
        #         maxi=max(maxi,count)
        
        # return maxi


        maxi=0
        n=len(nums)
        count=0
        for i in range(n):
            if  nums[i]==1:
                count+=1
            
            else:
                count=0
            
            maxi=max(maxi,count)
        return maxi


       

       
        