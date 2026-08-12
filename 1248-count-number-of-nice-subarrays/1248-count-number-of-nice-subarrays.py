class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        def counsubarray(nums,goal):
            if goal <0:
                return 0
            j,n,sum_of,index_count=0,len(nums),0,0

            for i in range(n):
                if nums[i]%2==1:
                    sum_of+=1

                while sum_of>goal:
                    if nums[j]%2==1:
                        sum_of-=1
                    j+=1
                
                index_count+=(i-j+1)
            
            return index_count
        
        ot=counsubarray(nums,k) -counsubarray(nums,k-1)
        return ot
            
            