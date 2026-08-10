class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        maxi=0
        j=0
        n=len(nums)
        count=0
        for i in range(n):
            if nums[i]==0:
                count+=1
            
            while count>k:
                if nums[j]==0:
                    count-=1
                j+=1
                    
            
            maxi=max(maxi,i-j+1)
        
        return maxi

        
