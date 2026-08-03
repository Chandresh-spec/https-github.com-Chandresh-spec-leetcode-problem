class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans=[]
        n=len(nums)-1
        for i in range(n):
            if i!=0 and nums[i]==nums[i-1]:
                continue
            
            j=i+1
            k=n

            while j<k:

                sum_of=nums[i]+nums[j]+nums[k]

                if sum_of<0:
                    j+=1
                elif sum_of>0:
                    k-=1
                
                else:
                    temp=[nums[i],nums[j],nums[k]]
                    ans.append(temp)
                    k-=1
                    j+=1

                    while j<k and nums[j]==nums[j-1]:
                        j+=1
                    
                    while k<n-1 and nums[k]==nums[k+1]:
                        k-=1
        return ans


        
      
       
                        

        



