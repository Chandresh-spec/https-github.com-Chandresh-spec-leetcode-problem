class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        j=0
        maxi=0
        hashmap={}
        max_val=0
        for i in range(len(s)):
            hashmap[s[i]]=hashmap.get(s[i],0)+1
            max_freq=max(hashmap.values())

            while i-j+1-max_freq>k:
                hashmap[s[j]]-=1
                j+=1

            
            
           
            maxi=max(maxi,i-j+1)
        
        return maxi

    


       
         



