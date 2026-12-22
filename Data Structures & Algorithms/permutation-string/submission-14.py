class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq1 = {}
        for i in range(len(s1)):
            freq1[s1[i]] = freq1.get(s1[i], 0) + 1

        l = 0
        r = 0
        freq = {}
        while r < len(s2):
            freq[s2[r]] = freq.get(s2[r], 0) + 1

            if r - l + 1 < len(s1):
                r = r + 1
                continue

            if freq == freq1:
                return True

            freq[s2[l]] -= 1
            if freq[s2[l]] == 0:
                del freq[s2[l]]

            l += 1
            r = r + 1

        return False


if __name__ == '__main__':
    # s = "dvdf"
    s1 = "ab"
    s2 = "lecabee"
    solution = Solution()
    maxLen = solution.checkInclusion(s1, s2)
    print(maxLen)