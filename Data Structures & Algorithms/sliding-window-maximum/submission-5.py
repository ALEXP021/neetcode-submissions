class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        dq = [0] * n
        head = 0
        tail = 0
        result = [0] * (n - k + 1)
        ridx = 0
        left_bound = 0

        for right in range(n):
            val = nums[right]

            while tail > head and nums[dq[tail - 1]] <= val:
                tail -= 1

            dq[tail] = right
            tail += 1

            left_bound = right - k + 1
            if dq[head] < left_bound:
                head += 1

            if right >= k - 1:
                result[ridx] = nums[dq[head]]
                ridx += 1

        return result