class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # n=len(nums)
        # arr=[0]*n

        # j=0
        # for i in range(n):
        #     if nums[i]!=0:
        #         arr[j]=nums[i]
        #         j+=1
            
        
        
        # for i in range(n):
        #     nums[i]=arr[i]
        



        # return nums



        n=len(nums)

        j=0

        for i in range(n):
            if nums[i]!=0:
                nums[j],nums[i]=nums[i],nums[j]
                j+=1
            

        return nums
      