class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cand1,cand2,count1,count2=None,None,0,0
        n=len(nums)

        for i in nums:
            if count1==0 and i!=cand2:
                cand1=i
                count1=1
            
            elif count2==0  and i!=cand1:
                cand2=i
                count2=1
            
            elif cand1==i :
                count1+=1
            
            elif cand2==i:
                count2+=1
            
            else:
                count1-=1
                count2-=1
            
        
        count1=0
        count2=0

        for i in nums:
            if i==cand1:
                count1+=1
            
            elif i==cand2:
                count2+=1
        

        if count1>n//3 and count2>n//3:
            return [cand1,cand2]
        
        elif count1>n//3 :
            return [cand1]
        
        elif count2>n//3:
           return [cand2]
        
        else:
            return []

