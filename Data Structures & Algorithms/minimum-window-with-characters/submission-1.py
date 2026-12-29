class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        need = [0] * 128
        for ch in t:
            need[ord(ch)] += 1

        window = [0] * 128
        have = 0
        required = sum(1 for x in need if x > 0)

        left = 0
        best_len = float('inf')
        best_left = 0

        for right in range(len(s)):
            c = ord(s[right])
            window[c] += 1
            if need[c] > 0 and window[c] == need[c]:
                have += 1

            while have == required:
                cur_len = right - left + 1
                if cur_len < best_len:
                    best_len = cur_len
                    best_left = left

                lc = ord(s[left])
                window[lc] -= 1
                if need[lc] > 0 and window[lc] < need[lc]:
                    have -= 1
                left += 1

        return s[best_left:best_left + best_len] if best_len != float('inf') else ""
        