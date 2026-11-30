class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = float("-inf")

        left, right = 0, len(heights) - 1

        while left < right:
            currHeight = min(heights[left], heights[right])
            currLength = right - left
            currArea = currHeight * currLength
            maxArea = max(currArea, maxArea)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return maxArea