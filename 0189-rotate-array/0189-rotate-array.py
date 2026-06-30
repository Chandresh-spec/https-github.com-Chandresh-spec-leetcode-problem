class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.

        """
        # n=len(nums)
        # arr=[0]*n
        # j=0
        # k=k%n

        # for i in range(n-k,n):
        #     arr[j]=nums[i]
        #     j+=1
        
        # for i in range(n-k):
        #     arr[j]=nums[i]
        #     j+=1
        

        # for i in range(len(nums)):
        #     nums[i]=arr[i]
        


        # return nums


        lb=0
        ub=len(nums)-1
        n=len(nums)
        k=k%n
        
        while lb <= ub :

            nums[lb],nums[ub]=nums[ub],nums[lb]
            lb+=1
            ub-=1
        

     


        lb=0
        ub=k-1

        while lb <=ub:
            nums[lb],nums[ub]=nums[ub],nums[lb]
            lb+=1
            ub-=1
        



        lb=k
        ub=len(nums)-1

        while lb <=ub:
            nums[lb],nums[ub]=nums[ub],nums[lb]
            lb+=1
            ub-=1

        return nums
            
        
        
    
       

        
        



       


    
        

        
            
        
    


