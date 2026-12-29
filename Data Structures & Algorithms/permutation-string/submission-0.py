class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        need = [0] * 26
        window = [0] * 26

        for ch in s1:
            need[ord(ch) - 97] += 1
        for i in range(n1):
            window[ord(s2[i]) - 97] += 1

    
        matches = sum(1 for i in range(26) if window[i] == need[i])
        if matches == 26:
            return True

        for i in range(n1, n2):
            add = ord(s2[i]) - 97
            rem = ord(s2[i - n1]) - 97

            
            if window[add] == need[add]:
                matches -= 1
            window[add] += 1
            if window[add] == need[add]:
                matches += 1

            
            if window[rem] == need[rem]:
                matches -= 1
            window[rem] -= 1
            if window[rem] == need[rem]:
                matches += 1

            if matches == 26:
                return True

        return False