class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        n=len(nums)
        copy_arr = [0] * n 
        j=0
        for i in range (n):
            if nums[i] != 0:
                copy_arr[j] = nums[i]
                j+=1
            
        
        for j in range(n):
            nums[j] = copy_arr[j]
        
        return nums
        