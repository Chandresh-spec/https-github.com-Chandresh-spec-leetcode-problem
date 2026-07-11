class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        ans=[]
        ds=[]
        def helper(index,count,k,n):

            if len(ds)==k:
                if count==n:
                    ans.append(ds[:])
                
                return
            

            for i in range(index,10):

                ds.append(i)
                helper(i+1,count+i,k,n)
                ds.pop()
        
        helper(1,0,k,n)
        return ans
        
        

        