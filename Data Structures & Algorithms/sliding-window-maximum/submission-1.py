from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()          # индексы, значения по убыванию
        result = []

        for right, val in enumerate(nums):
            # 1. убираем с хвоста всё, что <= текущего
            while dq and nums[dq[-1]] <= val:
                dq.pop()

            dq.append(right)

            # 2. убираем с головы то, что вышло за окно
            if dq[0] < right - k + 1:
                dq.popleft()

            # 3. как только окно сформировалось — пишем максимум
            if right >= k - 1:
                result.append(nums[dq[0]])

        return result
        