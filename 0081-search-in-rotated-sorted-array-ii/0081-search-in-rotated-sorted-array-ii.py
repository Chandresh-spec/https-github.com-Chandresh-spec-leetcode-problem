class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        lb,ub=0,len(nums)-1
        while lb <= ub :
            mid=(ub+lb)//2

            if nums[lb]==nums[mid]:
                if nums[lb]==target:
                    return True
                lb+=1
                continue
            if nums[mid]==nums[ub]:
                if nums[ub]==target:
                    return True
                ub-=1
                continue

            if nums[mid]==target:
                return True

            if nums[lb]<= nums[mid]:
                if nums[lb]<=target<=nums[mid]:
                    ub=mid-1
                
                else:
                    lb=mid+1
            else:
                if nums[mid]<=target<=nums[ub]:
                    lb=mid+1
                else:
                    ub=mid-1
            
        return False
        

       