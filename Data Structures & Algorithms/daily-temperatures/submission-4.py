class Solution:
     def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        result = [0] * n
        stack = []
        push = stack.append
        pop = stack.pop

        for i, t in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < t:
                prev = pop()
                result[prev] = i - prev
            push(i)

        return result  