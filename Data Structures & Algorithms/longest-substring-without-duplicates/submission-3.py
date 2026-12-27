class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen = [-1] * 128
        left = 0
        best = 0

        for right, code in enumerate(s.encode()):
            prev = last_seen[code]
            if prev >= left:
                left = prev + 1
            last_seen[code] = right

            cur = right - left + 1
            if cur > best:
                best = cur

        return best