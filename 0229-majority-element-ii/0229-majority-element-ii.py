class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cand1,cand2,count1,count2=None,None,0,0

        for ele in nums:
            if count1 == 0 and ele != cand2:
                cand1 = ele 
                count1 = 1
            
            elif cand1 == ele :
                count1 += 1
            
            elif count2 == 0 and ele != cand1:
                cand2 = ele
                count2 = 1
            
            elif cand2 == ele :
                count2 += 1
            
            else:
                count1 -= 1
                count2 -= 1
        
    
        
        
       
        count1 = 0
        count2 = 0
        for ele in nums :
            if cand1 == ele :
                count1 += 1
            
            elif cand2 == ele :
                count2 += 1
        

        cand1_exist=False
        cand2_exist = False

        if count1 > len(nums) // 3:
            cand1_exist = True
        
        if count2 > len(nums) // 3:
            cand2_exist = True
        
        if cand1_exist and cand2_exist :
            return [cand1,cand2]
        
        elif cand1_exist:
            return [cand1]
        elif cand2_exist:
            return [cand2]
        else:
            return []

        
