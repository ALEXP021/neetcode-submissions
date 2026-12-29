from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = [0] * len(nums)   # предвыделенный буфер
        head = 0
        tail = 0               # tail — exclusive
        result = []
        res_append = result.append

        for right in range(len(nums)):
            val = nums[right]

            # удаляем с хвоста
            while tail > head and nums[dq[tail - 1]] <= val:
                tail -= 1

            dq[tail] = right
            tail += 1

            # удаляем с головы
            if dq[head] < right - k + 1:
                head += 1

            if right >= k - 1:
                res_append(nums[dq[head]])

        return result
        