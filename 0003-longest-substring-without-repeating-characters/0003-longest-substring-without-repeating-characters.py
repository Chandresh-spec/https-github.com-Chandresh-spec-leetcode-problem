class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        j=0
        maxi=0
        hashmap={}
        for i in range(n):
            if s[i] in hashmap and hashmap[s[i]]>=j:
                j=hashmap[s[i]]+1
            
            hashmap[s[i]]=i
            maxi=max(maxi,i-j+1)
        
        return maxi
