class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)

        
        left, right = 0, n - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        pivot = left

        
        if nums[pivot] == target:
            return pivot
        if nums[0] == target:
            return 0
        if nums[n - 1] == target:
            return n - 1

        
        if nums[pivot] < target <= nums[n - 1]:
            left, right = pivot + 1, n - 1
        else:
            left, right = 0, pivot - 1

        
        while left <= right:
            mid = (left + right) // 2
            val = nums[mid]
            if val == target:
                return mid
            if val < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1