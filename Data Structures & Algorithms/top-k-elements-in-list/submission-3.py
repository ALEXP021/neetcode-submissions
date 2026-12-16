class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        
        unique = list(count.keys())
        m = len(unique)
        bucket = [-1] * (n + 1)
        next_arr = [-1] * m
        for i, num in enumerate(unique):
            f = count[num]
            next_arr[i] = bucket[f]
            bucket[f] = i

        
        result = []
        for f in range(n, 0, -1):
            i = bucket[f]
            while i != -1:
                result.append(unique[i])
                if len(result) == k:
                    return result
                i = next_arr[i]
        return result  