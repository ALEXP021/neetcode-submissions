class Solution:
     def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        result = [0] * n
        stack = []  # индексы дней, ждущих более тёплый день

        for i, t in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < t:
                prev = stack.pop()
                result[prev] = i - prev
            stack.append(i)

        return result        