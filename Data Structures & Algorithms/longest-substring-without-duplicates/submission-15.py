class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen =  {}
        maxLen = 0
        l = 0
        
        for r in range(len(s)):
            if s[r] in seen and l <= seen[s[r]]:
                l = seen[s[r]] + 1
                # seen[s[r]] = r
            seen[s[r]] = r
            maxLen = max(r-l+1,maxLen)
        
        return maxLen

