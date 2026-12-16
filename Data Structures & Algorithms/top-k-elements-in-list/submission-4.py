class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        offset = 10000
        size = 20001
        freq = [0] * size
        for num in nums:
            freq[num + offset] += 1

        # bucket sort по частотам
        bucket = [[] for _ in range(n + 1)]
        for idx, f in enumerate(freq):
            if f:
                bucket[f].append(idx - offset)

        result = []
        for f in range(n, 0, -1):
            if bucket[f]:
                result.extend(bucket[f])
                if len(result) >= k:
                    return result[:k]
        return result