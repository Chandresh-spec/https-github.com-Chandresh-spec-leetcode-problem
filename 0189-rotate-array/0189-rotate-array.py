class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.

        """
        n=len(nums)
        arr=[0]*n
        j=0
        k=k%n

        for i in range(n-k,n):
            arr[j]=nums[i]
            j+=1
        
        for i in range(n-k):
            arr[j]=nums[i]
            j+=1
        

        for i in range(len(nums)):
            nums[i]=arr[i]
        


        return nums
        
        
    
       

        
        



       


    
        

        
            
        
    


