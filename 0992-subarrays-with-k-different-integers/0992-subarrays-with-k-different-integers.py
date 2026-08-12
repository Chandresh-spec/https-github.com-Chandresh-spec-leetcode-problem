class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        def subarray(nums,k):
            j=0
            count=0
            hashmap={}
            for i in range(len(nums)):
                hashmap[nums[i]]=hashmap.get(nums[i],0)+1

                while len(hashmap)>k:
                    hashmap[nums[j]]=hashmap.get(nums[j],0)-1
                    if hashmap[nums[j]]==0:
                        hashmap.pop(nums[j])

                    j+=1
                count+=(i-j+1)


            return count

        ot=subarray(nums,k)-subarray(nums,k-1)

        return ot       


           