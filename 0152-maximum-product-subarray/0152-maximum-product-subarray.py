class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        # if len(nums) == 1:
        #     return nums[0]
        # maxi=0
        # n=len(nums)
        # for i in range(n):
        #     product_count=1
        #     for j in range(i,n):
        #         product_count= product_count * nums[j]

        #         maxi=max(maxi,product_count)
            

        # return maxi

        prefix = 1
        suffix = 1
        n = len(nums)
        maxi= float('-inf')
        for i in range(n):
            prefix = prefix * nums[i]

            suffix = suffix * nums[n-i-1]

            maxi=max(maxi,max(prefix,suffix))

            if suffix == 0:
                suffix = 1
            if prefix == 0:
                prefix = 1
            
            
        

        return maxi
        