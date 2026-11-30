class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = float("-inf")
        n = len(heights) - 1
        left, right = 0, n

        while left < right:
            currHeight = min(heights[left], heights[right])
            currLength = right - left
            maxArea = max(maxArea, (currHeight * currLength))

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return maxArea