class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        if k == 1:
            return nums
        if k == n:
            return [max(nums)]

        dq = [0] * n
        head = 0
        tail = 0
        result = [0] * (n - k + 1)
        ridx = 0

        for right in range(n):
            val = nums[right]

            while tail > head and nums[dq[tail - 1]] <= val:
                tail -= 1

            dq[tail] = right
            tail += 1

            if dq[head] < right - k + 1:
                head += 1

            if right >= k - 1:
                result[ridx] = nums[dq[head]]
                ridx += 1

        return result