class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        def subarrysum(nums,goal):
            if goal <0:
                return 0
            j,n,sum_of,index_count=0,len(nums),0,0

            for i in range(n):

                sum_of+=nums[i]

                while sum_of>goal:
                    sum_of-=nums[j]
                    j+=1
                
                index_count+=(i-j+1)
            
            return index_count
        
        ot=subarrysum(nums,goal)-subarrysum(nums,goal-1)
        return ot

    
       

       
       

        