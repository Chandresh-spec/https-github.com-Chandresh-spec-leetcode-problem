class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.

        """
        # n=len(nums)
        # for i in range(k):
        #     nums.insert(0,nums[n-1])
        #     nums.pop()
        
        # return nums
        
        if len(nums)==1:
            return nums

        def reverse_ele(start,end,arr):
            while start <= end:
                arr[start],arr[end]=arr[end],arr[start]

                start+=1
                end-=1
            
            return arr
        
        n=len(nums)
        k=k%n
        nums=reverse_ele(0,n-1,nums)

        nums=reverse_ele(0,k-1,nums)

        nums=reverse_ele(k,n-1,nums)

        return nums

        

        
        
    
       

        
        



       


    
        

        
            
        
    


