class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        lb,ub=0,len(nums)-1
       
        while lb <= ub :
            mid=(ub+lb)//2

            if target == nums[mid]:
                return mid

            if nums[mid]> target:
                ub=mid-1
            else:
                lb=mid+1
        
        return lb
