class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = float("-inf")

        left, right = 0, len(heights) - 1

        while left < right:
            height = min(heights[left], heights[right])
            length = right - left
            maxArea = max(maxArea, height * length)

            if heights[left] > heights[right]:
                right -= 1
            else:
                left +=1 
        
        return maxArea