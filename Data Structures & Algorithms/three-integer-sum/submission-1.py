class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        result = []
        append = result.append

        i = 0
        while i < n - 2:
            a = nums[i]
            if a > 0:
                break

            left, right = i + 1, n - 1
            target = -a

            while left < right:
                s = nums[left] + nums[right]
                if s == target:
                    append([a, nums[left], nums[right]])
                    prev_l, prev_r = nums[left], nums[right]
                    left += 1
                    right -= 1
                    # пропускаем дубликаты ТОЛЬКО для prev_l / prev_r
                    while left < right and nums[left] == prev_l:
                        left += 1
                    while left < right and nums[right] == prev_r:
                        right -= 1
                elif s < target:
                    left += 1
                else:
                    right -= 1

            # пропуск дубликатов для i
            i += 1
            while i < n - 2 and nums[i] == a:
                i += 1

        return result