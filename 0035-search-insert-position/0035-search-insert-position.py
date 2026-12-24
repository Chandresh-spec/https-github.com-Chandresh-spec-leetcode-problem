class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
            lb,ub=0,len(nums)-1
            ans=len(nums)

            while lb <= ub :
                mid=(ub+lb)//2

                if nums[mid] >= target:
                    ans=mid
                    ub=mid-1

                
                else:
                    lb=mid+1
            
            return ans
