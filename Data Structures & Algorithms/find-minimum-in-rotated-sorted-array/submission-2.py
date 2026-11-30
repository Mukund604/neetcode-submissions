class Solution:
    def findMin(self, nums: List[int]) -> int:
        # we need to identify the left and right bounds. 
        n = len(nums)
        left, right = 0, n - 1
        while left < right:
            midIndex = left + (right - left) // 2
            if nums[midIndex] > nums[right]:
                left = midIndex + 1
            else:
                right = midIndex
        return nums[right]