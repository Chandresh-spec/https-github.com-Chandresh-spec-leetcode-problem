class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans=[]
        ds=[]
        def helper(index):
            ans.append(ds[:])

            if index==len(nums):
                return
            

            for i in range(index,len(nums)):

                if i>index and nums[i]==nums[i-1]:
                    continue
                
                ds.append(nums[i])
                helper(i+1)
                ds.pop()
        
        helper(0)
        return ans