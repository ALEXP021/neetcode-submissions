class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        prefix = 1
        for num in nums:
            res.append(prefix)
            prefix *= num

        suffix = 1
        for i, num in zip(range(len(nums) - 1, -1, -1), reversed(nums)):
            res[i] *= suffix
            suffix *= num

        return res    