class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums) - 1
        if n < 1:
            if nums[0] == target:
                return 0
            return -1
        left, right = 0, n

        #We are finding the pivot point for the array
        while left < right:
            midIndex = left + (right - left) // 2
            if nums[midIndex] > nums[right]:
                left = midIndex + 1
            else:
                right = midIndex

        pivotPoint = left
        print("Pivot Point for the array: ", pivotPoint)


        #We need to narrow donw the left and right pointer.
        left, right = 0, n

        if pivotPoint == 0:
            pass
        elif target >= nums[0]:
            left, right = 0, pivotPoint - 1
        else:
            left, right = pivotPoint, n
        

        while left <= right:
            midIndex = left + (right - left) // 2
            print("Left : ", nums[left], "Right : ", nums[right], "MidIndex : ", nums[midIndex])
            if nums[midIndex] == target:
                return midIndex
            elif nums[midIndex] < target:
                left = midIndex + 1
            else:
                right = midIndex - 1
        return -1