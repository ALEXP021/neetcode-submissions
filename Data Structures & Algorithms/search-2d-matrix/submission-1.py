class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        flat = [x for row in matrix for x in row]   # O(m*n)
        left, right = 0, len(flat) - 1

        while left <= right:
            mid = (left + right) // 2
            val = flat[mid]

            if val == target:
                return True
            if val < target:
                left = mid + 1
            else:
                right = mid - 1

        return False
        