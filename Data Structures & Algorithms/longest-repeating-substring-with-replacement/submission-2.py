class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = [0] * 26
        left = 0
        max_freq = 0
        best = 0

        for right in range(len(s)):
            idx = ord(s[right]) - 65
            count[idx] += 1
            if count[idx] > max_freq:
                max_freq = count[idx]

        
            while (right - left + 1) - max_freq > k:
                count[ord(s[left]) - 65] -= 1
                left += 1

            cur = right - left + 1
            if cur > best:
                best = cur

        return best