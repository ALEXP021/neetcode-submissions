class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            mid_val = nums[mid]
            right_val = nums[right]

            if mid_val > right_val:
                left = mid + 1
            else:
                right = mid

        return nums[left]
        