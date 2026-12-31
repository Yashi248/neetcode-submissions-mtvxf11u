class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen =  set()
        maxLen = 1
        l = 0
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1
        
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l+=1
            seen.add(s[r])
            maxLen = max(r-l+1,maxLen)
        
        return maxLen

