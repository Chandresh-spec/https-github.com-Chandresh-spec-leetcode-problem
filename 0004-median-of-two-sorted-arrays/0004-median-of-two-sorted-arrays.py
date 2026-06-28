class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        arr=[]

        left1=0
        left2=0

        while left1<len(nums1) and left2<len(nums2):

            if nums1[left1]<=nums2[left2]:
                arr.append(nums1[left1])
                left1+=1
            
            else:
                arr.append(nums2[left2])
                left2+=1
            
        
        while left1<len(nums1):
            arr.append(nums1[left1])
            left1+=1
        

        while left2<len(nums2):
            arr.append(nums2[left2])
            left2+=1
     
        # return arr
        n=len(arr)
        mid=n//2

        if n %2==1:
            return arr[mid]
        

        return (arr[mid]+arr[mid-1])/2
        
        




        

            
      
         



        







         


        