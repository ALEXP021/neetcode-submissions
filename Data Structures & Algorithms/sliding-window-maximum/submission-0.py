from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()
        result = []
        append = dq.append
        pop = dq.pop
        popleft = dq.popleft
        res_append = result.append
        n = len(nums)

        for right in range(n):
            val = nums[right]

            while dq and nums[dq[-1]] <= val:
                pop()

            append(right)

            if dq[0] < right - k + 1:
                popleft()

            if right >= k - 1:
                res_append(nums[dq[0]])

        return result
        