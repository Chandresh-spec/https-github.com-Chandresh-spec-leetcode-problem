class Solution:
    def search(self, nums: List[int], target: int) -> int:

        lb,ub=0,len(nums)-1

        while lb <= ub :
            mid=(ub+lb)//2

            if target== nums[mid]:
                return mid
            
            elif target > nums[mid]:
                lb=mid+1
            else:
                ub=mid-1
        
        return -1
        
        