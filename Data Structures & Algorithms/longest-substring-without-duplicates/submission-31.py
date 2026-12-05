class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if len(s) == 0: 
            return 0 
        
        if len(s) == 1: 
            return 1

        bestlen = 1  

        left = 0 

        seen = set()  
        seen.add(s[left]) 

        for right in range(1, len(s)): 
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right]) 
            bestlen = max(bestlen, right - left + 1)

        return bestlen
        