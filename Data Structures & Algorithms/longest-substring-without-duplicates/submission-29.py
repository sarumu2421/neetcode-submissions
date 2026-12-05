class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if len(s) == 0: 
            return 0 
        
        if len(s) == 1: 
            return 1

        bestlen = 1  

        left = 0 
        right = 1 

        seen = {}  
        seen[s[left]] = left

        while right < len(s): 
            while s[right] in seen:
                seen.pop(s[left])
                left += 1
            seen[s[right]] = right 
            bestlen = max(bestlen, right - left + 1)

            right += 1

        return bestlen
        