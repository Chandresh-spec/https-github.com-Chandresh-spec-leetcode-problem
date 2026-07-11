class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        ans=[]
        ds=[]
        def helper(index,target):
            if index==len(candidates):
                if target==0:
                    ans.append(ds[:])
                return
            

            if target>=candidates[index]:
                ds.append(candidates[index])
                helper(index,target-candidates[index])
                ds.pop()
            
            helper(index+1,target)
        

        helper(0,target)
        return ans

