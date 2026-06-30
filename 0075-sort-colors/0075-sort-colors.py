class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count1=0
        count2=0
        count3=0
        for clr in nums:
            if clr==0:
                count1+=1
            elif clr==1:
                count2+=1
            else:
                count3+=1
       
        

        j=0
        if count!=0:
            for i in range(count1):
                nums[j]=0
                j+=1
        if count!=0:
            for i in range(count2):
                nums[j]=1
                j+=1
        if count!=0:
            for i in range(count3):
                nums[j]=2
                j+=1
            

        return nums
        

        