class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        best = 0

        h_left = heights[left]
        h_right = heights[right]

        while left < right:
            
            if h_left < h_right:
                area = h_left * (right - left)
                left += 1
                if left < right:
                    h_left = heights[left]
            else:
                area = h_right * (right - left)
                right -= 1
                if left < right:
                    h_right = heights[right]

            if area > best:
                best = area

        return best
        