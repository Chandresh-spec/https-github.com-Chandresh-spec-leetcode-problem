class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        n=len(nums)
        st=set()
        for a in range(n):
            for b in range(a+1,n):
                hashmap=set()
                for c in range(b+1,n):
                    
                    sum_of= (nums[a]+nums[b]+nums[c])
                    need=target-sum_of
                    if need in hashmap:
                        temp=[nums[a],nums[b],nums[c],need]
                        temp.sort()
                        st.add(tuple(temp))
                    
                    hashmap.add(nums[c])
        

        ans=[list(item) for item in st]
        return ans

                   

            

          




                


  

        