class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights)
        maxArea = float("-inf")

        for i in range(right):
            for j in range(right):
                if i == j:
                    continue
                currArea = (min(heights[i], heights[j]) * (j - i))
                maxArea = max(currArea, maxArea)
        return maxArea

