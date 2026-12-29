from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        need = Counter(t)              
        window = Counter()             
        have = 0                       
        required = len(need)           

        left = 0
        best_len = float('inf')
        best_left = 0

        for right, ch in enumerate(s):
            window[ch] += 1
            if ch in need and window[ch] == need[ch]:
                have += 1

            # пока окно покрывает t — сжимаем
            while have == required:
                cur_len = right - left + 1
                if cur_len < best_len:
                    best_len = cur_len
                    best_left = left

                # убираем s[left]
                window[s[left]] -= 1
                if s[left] in need and window[s[left]] < need[s[left]]:
                    have -= 1
                left += 1

        return s[best_left:best_left + best_len] if best_len != float('inf') else ""
        