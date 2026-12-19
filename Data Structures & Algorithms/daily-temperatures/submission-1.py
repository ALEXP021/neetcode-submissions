class Solution:
     def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        result = [0] * len(temperatures)
        stack = []

        for i, t in enumerate(temperatures):
            while stack and stack[-1][0] < t:
                _, prev_idx = stack.pop()
                result[prev_idx] = i - prev_idx
            stack.append((t, i))

        return result
        