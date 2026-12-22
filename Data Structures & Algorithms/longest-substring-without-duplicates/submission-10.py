class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:          # 空字符串直接返回 0
            return 0
        maxLen = 1

        l = 0 
        ch2l = {}
        ch2l[s[0]] = 0
        for r in range(1, len(s)):
            
            if s[r] in ch2l:
                while s[r] in ch2l:  # 有重复，就一直删车头
                    del ch2l[s[l]]
                    l += 1
                ch2l[s[r]] = r
            else:
                maxLen = max(maxLen, r-l+1)
                ch2l[s[r]] = r
                # print(maxLen, l, r, ch2l)
                
        return maxLen