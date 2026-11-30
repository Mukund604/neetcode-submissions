class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def binarySearch(left, right, nums, target):
            while left <= right:
                mid = (left + right) // 2
                
                if nums[mid] == target:
                    return mid
                if nums[mid] <= target:
                    left = mid + 1
                else:
                    right = mid - 1
            return -1
        
        # We need to find the min elemtn to find the roatted array index.
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        min_index = left
        print(nums[min_index], min_index)

        left, right = 0 , len(nums) - 1

        if min_index == 0:
            left, right = 0, len(nums) - 1
        elif nums[left] <= target >= nums[min_index]:
            left, right = 0, min_index - 1
        else:
            left, right = min_index, len(nums) - 1
        
        print(left, right, nums, target, min_index)
        return binarySearch(left, right, nums, target)

                