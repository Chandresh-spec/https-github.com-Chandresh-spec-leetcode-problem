class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        count=0
        hashmap={
            "a":-1,
            "b":-1,
            "c":-1
        }

        for i in range(len(s)):

            hashmap[s[i]]=i

            if (hashmap['a']!= -1 and hashmap['b']!= -1 and hashmap['c']!= -1 ):
                count+=min(hashmap.values())+1
        

        return count
        
        
        
        
        